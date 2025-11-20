"""
Intent router - Endpoints for intent classification.
"""
from fastapi import APIRouter, HTTPException
import logging

from backend.app.models.schemas import IntentRequest, IntentClassificationResult, IntentType
from backend.app.services.intent_service import get_intent_service

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/classify", response_model=IntentClassificationResult)
async def classify_intent(request: IntentRequest):
    """
    Classify the intent of a text.
    
    This endpoint only performs intent classification without executing
    the full chat pipeline.
    """
    try:
        intent_service = get_intent_service()
        
        result = intent_service.classify(request.text)
        
        return IntentClassificationResult(
            intent=IntentType(result["intent"]),
            confidence=result["confidence"],
            metadata=result.get("metadata", {})
        )
    
    except Exception as e:
        logger.error(f"Error classifying intent: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/intents")
async def list_intents():
    """List all available intent types."""
    return {
        "intents": [intent.value for intent in IntentType],
        "count": len(IntentType)
    }


@router.get("/health")
async def intent_health():
    """Check intent service health."""
    intent_service = get_intent_service()
    
    return {
        "status": "healthy" if intent_service.is_ready() else "unhealthy",
        "model_loaded": intent_service.classifier is not None
    }
