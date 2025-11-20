"""
RAG (Retrieval Augmented Generation) service.
Handles document ingestion, embedding, and similarity search.
"""
import logging
from typing import List, Dict, Any, Optional
import uuid

from backend.app.services.embedding_service import get_embedding_service
from backend.app.db import get_db

logger = logging.getLogger(__name__)


class RAGService:
    """Service for RAG operations."""
    
    def __init__(self):
        """Initialize the RAG service."""
        self.embedding_service = get_embedding_service()
        self.default_collection = "knowledge_base"
    
    async def ingest_documents(
        self,
        documents: List[str],
        metadata: Optional[List[Dict[str, Any]]] = None,
        collection_name: str = None
    ) -> Dict[str, Any]:
        """
        Ingest documents into the vector database.
        
        Args:
            documents: List of document texts
            metadata: Optional metadata for each document
            collection_name: Collection/table name
            
        Returns:
            Ingestion result
        """
        if collection_name is None:
            collection_name = self.default_collection
        
        try:
            # Generate embeddings
            embeddings = await self.embedding_service.generate_embeddings(documents)
            
            # Prepare documents for insertion
            doc_records = []
            for i, (doc, emb) in enumerate(zip(documents, embeddings)):
                record = {
                    "id": str(uuid.uuid4()),
                    "content": doc,
                    "embedding": emb,
                    "metadata": metadata[i] if metadata and i < len(metadata) else {}
                }
                doc_records.append(record)
            
            # Insert into database via Supabase MCP
            # This will be implemented with actual MCP calls
            db = get_db()
            await db.insert_embeddings(collection_name, doc_records)
            
            logger.info(f"Ingested {len(documents)} documents into {collection_name}")
            
            return {
                "num_documents": len(documents),
                "collection_name": collection_name,
                "success": True,
                "message": f"Successfully ingested {len(documents)} documents"
            }
        except Exception as e:
            logger.error(f"Error ingesting documents: {e}")
            return {
                "num_documents": 0,
                "collection_name": collection_name,
                "success": False,
                "message": f"Error: {str(e)}"
            }
    
    async def search(
        self,
        query: str,
        limit: int = 5,
        collection_name: str = None
    ) -> Dict[str, Any]:
        """
        Search for similar documents.
        
        Args:
            query: Search query
            limit: Maximum number of results
            collection_name: Collection/table name
            
        Returns:
            Search results with documents and scores
        """
        if collection_name is None:
            collection_name = self.default_collection
        
        try:
            # Generate query embedding
            query_embedding = await self.embedding_service.generate_embedding(query)
            
            # Search in database
            db = get_db()
            results = await db.search_similar(
                collection_name,
                query_embedding,
                limit
            )
            
            # Format results
            documents = [r.get("content", "") for r in results]
            sources = [r.get("id", "") for r in results]
            scores = [r.get("similarity", 0.0) for r in results]
            
            logger.info(f"Found {len(documents)} similar documents")
            
            return {
                "documents": documents,
                "sources": sources,
                "relevance_scores": scores
            }
        except Exception as e:
            logger.error(f"Error searching documents: {e}")
            return {
                "documents": [],
                "sources": [],
                "relevance_scores": []
            }
    
    def is_ready(self) -> bool:
        """Check if the service is ready."""
        return self.embedding_service.is_ready()


# Global RAG service instance
_rag_service: RAGService = None


def get_rag_service() -> RAGService:
    """Get the global RAG service instance."""
    global _rag_service
    if _rag_service is None:
        _rag_service = RAGService()
    return _rag_service
