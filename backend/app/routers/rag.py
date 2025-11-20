"""
RAG router - Endpoints for document ingestion and retrieval.
"""
from fastapi import APIRouter, HTTPException
import logging

from backend.app.models.schemas import (
    DocumentIngestRequest,
    DocumentIngestResponse,
    EmbeddingRequest,
    EmbeddingResponse
)
from backend.app.services.rag_service import get_rag_service
from backend.app.services.embedding_service import get_embedding_service

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/ingest", response_model=DocumentIngestResponse)
async def ingest_documents(request: DocumentIngestRequest):
    """
    Ingest documents into the RAG knowledge base.
    
    Documents are embedded and stored in the vector database for retrieval.
    """
    try:
        rag_service = get_rag_service()
        
        result = await rag_service.ingest_documents(
            documents=request.documents,
            metadata=request.metadata,
            collection_name=request.collection_name
        )
        
        return DocumentIngestResponse(**result)
    
    except Exception as e:
        logger.error(f"Error ingesting documents: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/search")
async def search_documents(query: str, limit: int = 5, collection: str = "knowledge_base"):
    """
    Search for similar documents in the knowledge base.
    """
    try:
        rag_service = get_rag_service()
        
        results = await rag_service.search(
            query=query,
            limit=limit,
            collection_name=collection
        )
        
        return results
    
    except Exception as e:
        logger.error(f"Error searching documents: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/embeddings", response_model=EmbeddingResponse)
async def generate_embeddings(request: EmbeddingRequest):
    """
    Generate embeddings for texts.
    
    This is a utility endpoint for testing and debugging.
    """
    try:
        embedding_service = get_embedding_service()
        
        embeddings = await embedding_service.generate_embeddings(request.texts)
        
        return EmbeddingResponse(
            embeddings=embeddings,
            model="text-embedding-3-small"
        )
    
    except Exception as e:
        logger.error(f"Error generating embeddings: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def rag_health():
    """Check RAG service health."""
    rag_service = get_rag_service()
    embedding_service = get_embedding_service()
    
    return {
        "status": "healthy" if (rag_service.is_ready() and embedding_service.is_ready()) else "degraded",
        "embedding_service": embedding_service.is_ready(),
        "rag_service": rag_service.is_ready()
    }
