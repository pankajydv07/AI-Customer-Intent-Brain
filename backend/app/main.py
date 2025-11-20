"""
Main FastAPI application for AI Customer Intent Brain.
Orchestrates intent classification, RAG, and tool execution.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from .config import settings
from .db import init_db

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan context manager.
    Handles startup and shutdown events.
    """
    # Startup
    logger.info("Starting AI Customer Intent Brain API...")
    
    # Validate configuration
    try:
        settings.validate_required_settings()
        logger.info("Configuration validated successfully")
    except ValueError as e:
        logger.error(f"Configuration validation failed: {e}")
        # Continue in development mode, but log warning
        if settings.environment == "production":
            raise
    
    # Initialize database
    # Note: project_id should be extracted from SUPABASE_URL or set separately
    # For now, using placeholder - user should fill .env
    logger.info("Database initialization ready (awaiting Supabase project ID)")
    
    yield
    
    # Shutdown
    logger.info("Shutting down AI Customer Intent Brain API...")


# Create FastAPI application
app = FastAPI(
    title="AI Customer Intent Brain",
    description="Intelligent customer support system with intent classification, RAG, and tool execution",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint - API health check."""
    return {
        "message": "AI Customer Intent Brain API",
        "status": "running",
        "version": "1.0.0",
        "environment": settings.environment
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "environment": settings.environment,
        "debug": settings.debug
    }


# Import routers
from .routers import chat, intent, rag, tools

# Register routers
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(intent.router, prefix="/api/intent", tags=["intent"])
app.include_router(rag.router, prefix="/api/rag", tags=["rag"])
app.include_router(tools.router, prefix="/api/tools", tags=["tools"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug
    )
