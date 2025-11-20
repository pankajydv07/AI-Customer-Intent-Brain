"""
Chat router - Main chat endpoint for customer interactions.
"""
from fastapi import APIRouter, HTTPException
from typing import Optional
import uuid
import logging

from backend.app.models.schemas import ChatRequest, ChatResponse
from backend.app.services.orchestrator import get_orchestrator

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint.
    
    Processes user messages through intent classification, RAG, tool execution,
    and LLM response generation.
    """
    try:
        orchestrator = get_orchestrator()
        
        # Generate or use existing conversation ID
        conversation_id = request.conversation_id or str(uuid.uuid4())
        
        # Process message
        result = await orchestrator.process_message(
            message=request.message,
            user_id=request.user_id,
            conversation_history=None  # TODO: Add conversation history from DB
        )
        
        # Build response
        response = ChatResponse(
            message=result["message"],
            intent=result["intent"],
            rag_context=result.get("rag_context"),
            tool_results=result.get("tool_results"),
            conversation_id=conversation_id
        )
        
        logger.info(f"Chat response generated for conversation {conversation_id}")
        
        return response
    
    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def chat_health():
    """Check chat service health."""
    orchestrator = get_orchestrator()
    
    return {
        "status": "healthy" if orchestrator.is_ready() else "degraded",
        "intent_service": orchestrator.intent_service.is_ready(),
        "rag_service": orchestrator.rag_service.is_ready(),
        "llm_client": orchestrator.client is not None
    }
