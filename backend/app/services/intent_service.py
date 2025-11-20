"""
Intent classification service.
Loads and uses the trained intent model for predictions.
"""
import logging
from pathlib import Path
from typing import Tuple, Dict, Any

from ml.intent_classifier.train_intent_model import IntentClassifier

logger = logging.getLogger(__name__)


class IntentService:
    """Service for intent classification."""
    
    def __init__(self, model_dir: Path = None):
        """
        Initialize the intent service.
        
        Args:
            model_dir: Directory containing the trained model
        """
        if model_dir is None:
            # Default model directory
            model_dir = Path(__file__).parent.parent.parent / "ml" / "intent_classifier" / "model"
        
        self.model_dir = model_dir
        self.classifier = None
        self._load_model()
    
    def _load_model(self) -> None:
        """Load the trained model."""
        try:
            if self.model_dir.exists():
                self.classifier = IntentClassifier.load(self.model_dir)
                logger.info("Intent classifier loaded successfully")
            else:
                logger.warning(f"Model directory not found: {self.model_dir}")
                logger.warning("Please train the model first by running train_intent_model.py")
        except Exception as e:
            logger.error(f"Error loading intent classifier: {e}")
            raise
    
    def classify(self, text: str) -> Dict[str, Any]:
        """
        Classify the intent of a text.
        
        Args:
            text: Input text to classify
            
        Returns:
            Dictionary with intent and confidence
        """
        if self.classifier is None:
            logger.error("Classifier not loaded")
            return {
                "intent": "unknown",
                "confidence": 0.0,
                "error": "Model not loaded"
            }
        
        try:
            intent, confidence = self.classifier.predict(text)
            
            return {
                "intent": intent,
                "confidence": float(confidence),
                "metadata": {}
            }
        except Exception as e:
            logger.error(f"Error classifying text: {e}")
            return {
                "intent": "unknown",
                "confidence": 0.0,
                "error": str(e)
            }
    
    def is_ready(self) -> bool:
        """Check if the service is ready."""
        return self.classifier is not None


# Global intent service instance
_intent_service: IntentService = None


def get_intent_service() -> IntentService:
    """Get the global intent service instance."""
    global _intent_service
    if _intent_service is None:
        _intent_service = IntentService()
    return _intent_service
