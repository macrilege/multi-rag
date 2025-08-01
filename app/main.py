"""FastAPI main application."""

from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import httpx
from loguru import logger

from app.config import settings
from app.models import (
    ChatRequest, ChatResponse, HealthResponse, ErrorResponse,
    IngestRequest, IngestResponse
)
from app.core.rag_service import RAGService
from app.core.auth import auth_manager, verify_api_key_and_rag_access, verify_api_key_basic
from app import __version__


# Initialize FastAPI app
app = FastAPI(
    title="Ollama RAG Chatbot",
    description="Multi-tenant RAG solution with Ollama and Llama 3.2",
    version=__version__,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize RAG service
rag_service = RAGService()


# Dependency for API key authentication
async def verify_api_key(api_key: Optional[str] = Header(None, alias=settings.api_key_header)):
    """Legacy dependency - use verify_api_key_basic instead."""
    return await verify_api_key_basic(api_key)


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    try:
        # Check Ollama availability
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{settings.ollama_base_url}/api/tags")
            ollama_available = response.status_code == 200
            
            if ollama_available:
                models_data = response.json()
                models_loaded = [model["name"] for model in models_data.get("models", [])]
            else:
                models_loaded = []
                
    except Exception as e:
        logger.error(f"Error checking Ollama status: {e}")
        ollama_available = False
        models_loaded = []
    
    return HealthResponse(
        status="healthy" if ollama_available else "degraded",
        version=__version__,
        ollama_available=ollama_available,
        models_loaded=models_loaded
    )


@app.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    api_key: str = Depends(verify_api_key_basic)
):
    """Chat endpoint for RAG-powered conversations with company-specific access control."""
    try:
        # Verify the API key has access to the requested RAG ID
        if not auth_manager.verify_company_access(api_key, request.rag_id):
            raise HTTPException(
                status_code=403,
                detail=f"API key does not have access to RAG ID '{request.rag_id}'"
            )
        
        response, sources = rag_service.query_rag(
            rag_id=request.rag_id,
            user_query=request.query,
            max_chunks=request.max_chunks,
            temperature=request.temperature
        )
        
        company_name = auth_manager.get_company_name(request.rag_id)
        logger.info(f"Chat request processed for {company_name} (RAG ID: {request.rag_id})")
        
        return ChatResponse(
            response=response,
            rag_id=request.rag_id,
            chunks_used=request.max_chunks or settings.default_max_chunks,
            sources=sources
        )
        
    except ValueError as e:
        logger.error(f"RAG query error for {request.rag_id}: {e}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error during chat for {request.rag_id}: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.post("/ingest", response_model=IngestResponse)
async def ingest_documents(
    request: IngestRequest,
    api_key: str = Depends(verify_api_key)
):
    """Endpoint for ingesting documents into a RAG knowledge base."""
    try:
        documents_processed, chunks_created = rag_service.ingest_documents(
            rag_id=request.rag_id,
            document_paths=request.document_paths,
            chunk_size=request.chunk_size,
            chunk_overlap=request.chunk_overlap
        )
        
        return IngestResponse(
            rag_id=request.rag_id,
            documents_processed=documents_processed,
            chunks_created=chunks_created,
            status="success"
        )
        
    except ValueError as e:
        logger.error(f"Document ingestion error for {request.rag_id}: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error during ingestion for {request.rag_id}: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.get("/rag-ids")
async def list_rag_ids(api_key: str = Depends(verify_api_key_basic)):
    """List RAG IDs accessible with the provided API key."""
    try:
        accessible_rag_ids = auth_manager.get_accessible_rag_ids(api_key)
        
        # Convert to list and add company names
        rag_list = []
        for rag_id in accessible_rag_ids:
            company_name = auth_manager.get_company_name(rag_id)
            rag_list.append({
                "rag_id": rag_id,
                "company_name": company_name
            })
        
        return {
            "rag_ids": list(accessible_rag_ids),
            "companies": rag_list,
            "count": len(accessible_rag_ids)
        }
    except Exception as e:
        logger.error(f"Error listing RAG IDs: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.delete("/rag/{rag_id}")
async def delete_rag_knowledge_base(
    rag_id: str,
    api_key: str = Depends(verify_api_key)
):
    """Delete a RAG knowledge base."""
    try:
        success = rag_service.delete_rag_knowledge_base(rag_id)
        if success:
            return {"message": f"Knowledge base for '{rag_id}' deleted successfully"}
        else:
            raise HTTPException(status_code=404, detail=f"Knowledge base for '{rag_id}' not found")
    except Exception as e:
        logger.error(f"Error deleting RAG knowledge base for {rag_id}: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


# Exception handlers
@app.exception_handler(ValueError)
async def value_error_handler(request, exc):
    """Handle ValueError exceptions."""
    return HTTPException(status_code=400, detail=str(exc))


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions."""
    logger.error(f"Unhandled exception: {exc}")
    return HTTPException(status_code=500, detail="Internal server error")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload
    )
