"""Pydantic models for API requests and responses."""

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    
    rag_id: str = Field(..., description="Company-specific RAG identifier")
    query: str = Field(..., min_length=1, description="User query")
    max_chunks: Optional[int] = Field(None, description="Maximum chunks to retrieve")
    temperature: Optional[float] = Field(None, ge=0.0, le=2.0, description="LLM temperature")


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    
    response: str = Field(..., description="Generated response")
    rag_id: str = Field(..., description="Company identifier used")
    chunks_used: int = Field(..., description="Number of retrieved chunks")
    sources: Optional[List[str]] = Field(None, description="Source document references")


class HealthResponse(BaseModel):
    """Response model for health check."""
    
    status: str = Field(..., description="Service status")
    version: str = Field(..., description="Application version")
    ollama_available: bool = Field(..., description="Ollama service availability")
    models_loaded: List[str] = Field(..., description="Available Ollama models")


class ErrorResponse(BaseModel):
    """Response model for errors."""
    
    error: str = Field(..., description="Error message")
    error_type: str = Field(..., description="Error type")
    rag_id: Optional[str] = Field(None, description="Related RAG ID if applicable")


class IngestRequest(BaseModel):
    """Request model for document ingestion."""
    
    rag_id: str = Field(..., description="Company-specific RAG identifier")
    document_paths: List[str] = Field(..., description="List of document file paths")
    chunk_size: Optional[int] = Field(None, description="Text chunk size")
    chunk_overlap: Optional[int] = Field(None, description="Chunk overlap size")


class IngestResponse(BaseModel):
    """Response model for document ingestion."""
    
    rag_id: str = Field(..., description="Company identifier")
    documents_processed: int = Field(..., description="Number of documents processed")
    chunks_created: int = Field(..., description="Number of text chunks created")
    status: str = Field(..., description="Ingestion status")


class CompanyConfig(BaseModel):
    """Model for company-specific configuration."""
    
    company_name: str = Field(..., description="Company display name")
    brand_values: List[str] = Field(default_factory=list, description="Company brand values")
    persona: Dict[str, Any] = Field(default_factory=dict, description="Persona configuration")
    retrieval: Dict[str, Any] = Field(default_factory=dict, description="Retrieval settings")
    prompt_template: Optional[str] = Field(None, description="Custom prompt template")
    custom_instructions: Optional[str] = Field(None, description="Additional custom instructions")
