"""Core RAG functionality for document processing and querying."""

import os
import yaml
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_community.document_loaders.word_document import Docx2txtLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.prompts import ChatPromptTemplate
from langchain_community.chat_models import ChatOllama
from langchain.schema.runnable import RunnablePassthrough
from langchain.schema.output_parser import StrOutputParser
from loguru import logger

from app.config import settings
from app.models import CompanyConfig


class RAGService:
    """Service for RAG operations including ingestion and querying."""
    
    def __init__(self):
        self.embeddings = OllamaEmbeddings(
            base_url=settings.ollama_base_url,
            model=settings.ollama_embedding_model
        )
        self.llm = ChatOllama(
            base_url=settings.ollama_base_url,
            model=settings.ollama_model,
            temperature=settings.default_temperature
        )
    
    def get_company_config(self, rag_id: str) -> CompanyConfig:
        """Load company-specific configuration."""
        config_path = settings.configs_root / f"{rag_id}.yaml"
        
        if config_path.exists():
            with open(config_path, 'r', encoding='utf-8') as f:
                config_data = yaml.safe_load(f)
                return CompanyConfig(**config_data)
        else:
            # Return default configuration
            logger.warning(f"No config found for rag_id '{rag_id}', using defaults")
            return CompanyConfig(
                company_name=rag_id.replace('_', ' ').title(),
                brand_values=["professionalism", "quality", "customer service"],
                persona={
                    "tone": "professional and helpful",
                    "style": "clear and informative"
                },
                retrieval={
                    "max_chunks": settings.default_max_chunks,
                    "similarity_threshold": 0.7
                }
            )
    
    def get_document_loader(self, file_path: str):
        """Get appropriate document loader based on file extension."""
        path_obj = Path(file_path)
        extension = path_obj.suffix.lower()
        
        if extension == '.pdf':
            return PyPDFLoader(file_path)
        elif extension in ['.docx', '.doc']:
            return Docx2txtLoader(file_path)
        elif extension in ['.txt', '.md']:
            return TextLoader(file_path, encoding='utf-8')
        else:
            raise ValueError(f"Unsupported file type: {extension}")
    
    def ingest_documents(
        self, 
        rag_id: str, 
        document_paths: List[str],
        chunk_size: Optional[int] = None,
        chunk_overlap: Optional[int] = None
    ) -> Tuple[int, int]:
        """
        Ingest documents into the vector store for a specific RAG ID.
        
        Returns:
            Tuple of (documents_processed, chunks_created)
        """
        chunk_size = chunk_size or settings.default_chunk_size
        chunk_overlap = chunk_overlap or settings.default_chunk_overlap
        
        # Load documents
        docs = []
        processed_count = 0
        
        for path in document_paths:
            if not os.path.exists(path):
                logger.warning(f"Document not found: {path}")
                continue
            
            try:
                loader = self.get_document_loader(path)
                docs.extend(loader.load())
                processed_count += 1
                logger.info(f"Loaded document: {path}")
            except Exception as e:
                logger.error(f"Error loading document {path}: {e}")
                continue
        
        if not docs:
            raise ValueError("No documents were successfully loaded")
        
        # Split into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )
        chunks = text_splitter.split_documents(docs)
        logger.info(f"Created {len(chunks)} chunks from {processed_count} documents")
        
        # Create or update vector store
        index_path = settings.storage_root / f"faiss_index_{rag_id}"
        
        if index_path.exists():
            # Load existing store and add new documents
            vectorstore = FAISS.load_local(
                str(index_path), 
                self.embeddings
            )
            vectorstore.add_documents(chunks)
            logger.info(f"Updated existing vector store for rag_id '{rag_id}'")
        else:
            # Create new vector store
            vectorstore = FAISS.from_documents(chunks, self.embeddings)
            logger.info(f"Created new vector store for rag_id '{rag_id}'")
        
        # Save to disk
        vectorstore.save_local(str(index_path))
        logger.info(f"Saved vector store to {index_path}")
        
        return processed_count, len(chunks)
    
    def query_rag(
        self, 
        rag_id: str, 
        user_query: str,
        max_chunks: Optional[int] = None,
        temperature: Optional[float] = None
    ) -> Tuple[str, List[str]]:
        """
        Query the RAG system for a specific company.
        
        Returns:
            Tuple of (response, source_references)
        """
        # Load vector store
        index_path = settings.storage_root / f"faiss_index_{rag_id}"
        
        if not index_path.exists():
            raise ValueError(f"No knowledge base found for rag_id '{rag_id}'. Please ingest documents first.")
        
        vectorstore = FAISS.load_local(
            str(index_path), 
            self.embeddings
        )
        
        # Get company configuration
        company_config = self.get_company_config(rag_id)
        max_chunks = max_chunks or company_config.retrieval.get("max_chunks", settings.default_max_chunks)
        
        # Retrieve relevant chunks
        retriever = vectorstore.as_retriever(search_kwargs={"k": max_chunks})
        retrieved_docs = retriever.get_relevant_documents(user_query)
        
        # Extract source references
        sources = [doc.metadata.get('source', 'Unknown') for doc in retrieved_docs]
        sources = list(set(sources))  # Remove duplicates
        
        # Build context from retrieved documents
        context = "\n\n".join([doc.page_content for doc in retrieved_docs])
        
        # Create persona-aware prompt
        template = self._build_prompt_template(company_config)
        prompt = ChatPromptTemplate.from_template(template)
        
        # Set temperature if provided
        if temperature is not None:
            self.llm.temperature = temperature
        
        # Build and run chain
        chain = (
            {
                "context": lambda _: context,
                "question": RunnablePassthrough(),
                "company_name": lambda _: company_config.company_name,
                "brand_values": lambda _: ", ".join(company_config.brand_values),
                "tone": lambda _: company_config.persona.get("tone", "professional"),
                "style": lambda _: company_config.persona.get("style", "informative")
            }
            | prompt
            | self.llm
            | StrOutputParser()
        )
        
        response = chain.invoke(user_query)
        logger.info(f"Generated response for rag_id '{rag_id}' with {len(retrieved_docs)} chunks")
        
        return response, sources
    
    def _build_prompt_template(self, company_config: CompanyConfig) -> str:
        """Build a company-specific prompt template."""
        
        # Check if company has a custom prompt template
        if hasattr(company_config, 'prompt_template') and company_config.prompt_template:
            # Use custom template if provided
            custom_template = company_config.prompt_template
            
            # Ensure it includes required placeholders
            if '{context}' in custom_template and '{question}' in custom_template:
                return custom_template
            else:
                logger.warning(f"Custom prompt template for {company_config.company_name} missing required placeholders. Using default.")
        
        # Default template with company-specific customization
        template = f"""You are {company_config.company_name}'s AI assistant. Your communication style should be {{tone}} and {{style}}.

Company Brand Values: {{brand_values}}

Your role is to provide accurate, helpful information based on the company's knowledge base. Always:
- Stay true to the company's brand and values
- Be {{tone}} in your responses  
- Provide {{style}} answers
- If the context doesn't contain relevant information, politely say you don't have that specific information available and suggest contacting a human representative

Context from company knowledge base:
{{context}}

User Question: {{question}}

Response:"""
        
        return template
    
    def list_available_rag_ids(self) -> List[str]:
        """List all available RAG IDs (vector stores)."""
        rag_ids = []
        
        for item in settings.storage_root.iterdir():
            if item.is_dir() and item.name.startswith("faiss_index_"):
                rag_id = item.name.replace("faiss_index_", "")
                rag_ids.append(rag_id)
        
        return sorted(rag_ids)
    
    def delete_rag_knowledge_base(self, rag_id: str) -> bool:
        """Delete a RAG knowledge base."""
        index_path = settings.storage_root / f"faiss_index_{rag_id}"
        
        if index_path.exists():
            import shutil
            shutil.rmtree(index_path)
            logger.info(f"Deleted knowledge base for rag_id '{rag_id}'")
            return True
        
        return False
