"""
Embedding service using OpenAI embeddings.
Generates vector embeddings for text for use in RAG.
"""
import logging
from typing import List
import openai
from openai import OpenAI

from backend.app.config import settings

logger = logging.getLogger(__name__)


class EmbeddingService:
    """Service for generating text embeddings."""
    
    def __init__(self):
        """Initialize the embedding service."""
        self.client = None
        self.model = "text-embedding-3-small"  # OpenAI's efficient embedding model
        self._initialize_client()
    
    def _initialize_client(self) -> None:
        """Initialize OpenAI client."""
        try:
            if settings.openai_api_key and settings.openai_api_key != "ADD_KEY_HERE":
                self.client = OpenAI(api_key=settings.openai_api_key)
                logger.info("Embedding service initialized with OpenAI")
            else:
                logger.warning("OpenAI API key not set. Embeddings will not work.")
        except Exception as e:
            logger.error(f"Error initializing embedding service: {e}")
    
    async def generate_embeddings(
        self,
        texts: List[str]
    ) -> List[List[float]]:
        """
        Generate embeddings for a list of texts.
        
        Args:
            texts: List of texts to embed
            
        Returns:
            List of embedding vectors
        """
        if not self.client:
            logger.error("OpenAI client not initialized")
            # Return dummy embeddings for development
            return [[0.0] * 1536 for _ in texts]
        
        try:
            response = self.client.embeddings.create(
                input=texts,
                model=self.model
            )
            
            embeddings = [item.embedding for item in response.data]
            logger.info(f"Generated {len(embeddings)} embeddings")
            
            return embeddings
        except Exception as e:
            logger.error(f"Error generating embeddings: {e}")
            # Return dummy embeddings as fallback
            return [[0.0] * 1536 for _ in texts]
    
    async def generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for a single text.
        
        Args:
            text: Text to embed
            
        Returns:
            Embedding vector
        """
        embeddings = await self.generate_embeddings([text])
        return embeddings[0]
    
    def is_ready(self) -> bool:
        """Check if the service is ready."""
        return self.client is not None


# Global embedding service instance
_embedding_service: EmbeddingService = None


def get_embedding_service() -> EmbeddingService:
    """Get the global embedding service instance."""
    global _embedding_service
    if _embedding_service is None:
        _embedding_service = EmbeddingService()
    return _embedding_service
