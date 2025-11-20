"""
Intent Classification Training Script.
Trains a classifier to identify customer intents from text.
"""
import json
import pickle
import logging
from pathlib import Path
from typing import List, Tuple, Dict, Any
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class IntentClassifier:
    """Intent classification model using TF-IDF + Logistic Regression."""
    
    def __init__(self):
        """Initialize the intent classifier."""
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            ngram_range=(1, 2),
            stop_words='english'
        )
        self.classifier = LogisticRegression(
            max_iter=1000,
            random_state=42
        )
        self.intent_labels = []
    
    def train(
        self,
        texts: List[str],
        labels: List[str]
    ) -> Dict[str, Any]:
        """
        Train the intent classifier.
        
        Args:
            texts: List of training texts
            labels: List of corresponding intent labels
            
        Returns:
            Training metrics
        """
        logger.info(f"Training on {len(texts)} examples...")
        
        # Store unique labels
        self.intent_labels = sorted(list(set(labels)))
        logger.info(f"Intent labels: {self.intent_labels}")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            texts, labels, test_size=0.2, random_state=42, stratify=labels
        )
        
        # Vectorize
        X_train_vec = self.vectorizer.fit_transform(X_train)
        X_test_vec = self.vectorizer.transform(X_test)
        
        # Train
        self.classifier.fit(X_train_vec, y_train)
        
        # Evaluate
        y_pred = self.classifier.predict(X_test_vec)
        accuracy = accuracy_score(y_test, y_pred)
        report = classification_report(y_test, y_pred, output_dict=True)
        
        logger.info(f"Training completed. Accuracy: {accuracy:.4f}")
        
        return {
            "accuracy": accuracy,
            "classification_report": report,
            "num_training_samples": len(X_train),
            "num_test_samples": len(X_test)
        }
    
    def predict(self, text: str) -> Tuple[str, float]:
        """
        Predict intent for a single text.
        
        Args:
            text: Input text
            
        Returns:
            Tuple of (predicted_intent, confidence)
        """
        X = self.vectorizer.transform([text])
        intent = self.classifier.predict(X)[0]
        proba = self.classifier.predict_proba(X)[0]
        confidence = float(max(proba))
        
        return intent, confidence
    
    def save(self, model_dir: Path) -> None:
        """
        Save the trained model.
        
        Args:
            model_dir: Directory to save model files
        """
        model_dir.mkdir(parents=True, exist_ok=True)
        
        # Save vectorizer
        with open(model_dir / "vectorizer.pkl", "wb") as f:
            pickle.dump(self.vectorizer, f)
        
        # Save classifier
        with open(model_dir / "classifier.pkl", "wb") as f:
            pickle.dump(self.classifier, f)
        
        # Save labels
        with open(model_dir / "labels.json", "w") as f:
            json.dump(self.intent_labels, f)
        
        logger.info(f"Model saved to {model_dir}")
    
    @classmethod
    def load(cls, model_dir: Path) -> 'IntentClassifier':
        """
        Load a trained model.
        
        Args:
            model_dir: Directory containing model files
            
        Returns:
            Loaded IntentClassifier instance
        """
        instance = cls()
        
        # Load vectorizer
        with open(model_dir / "vectorizer.pkl", "rb") as f:
            instance.vectorizer = pickle.load(f)
        
        # Load classifier
        with open(model_dir / "classifier.pkl", "rb") as f:
            instance.classifier = pickle.load(f)
        
        # Load labels
        with open(model_dir / "labels.json", "r") as f:
            instance.intent_labels = json.load(f)
        
        logger.info(f"Model loaded from {model_dir}")
        return instance


def create_sample_dataset() -> Tuple[List[str], List[str]]:
    """
    Create a sample dataset for training.
    
    Returns:
        Tuple of (texts, labels)
    """
    texts = [
        # Account Inquiry
        "What is my account balance?",
        "Can you check my account status?",
        "I need information about my account",
        "Show me my account details",
        "What's my current balance?",
        
        # Transaction History
        "Show me my recent transactions",
        "What are my last 10 transactions?",
        "I want to see my transaction history",
        "Can you list my recent payments?",
        "Show transaction details for this month",
        
        # Payment Request
        "I want to make a payment",
        "How do I transfer money?",
        "Can I send money to someone?",
        "Process a payment for me",
        "I need to pay someone",
        
        # Balance Check
        "Check my balance",
        "How much money do I have?",
        "What's my available balance?",
        "Tell me my account balance",
        "Current balance please",
        
        # Loan Inquiry
        "I want to apply for a loan",
        "What loan options do you have?",
        "Can I get a personal loan?",
        "Tell me about loan rates",
        "I need information about loans",
        
        # Card Management
        "I lost my card",
        "Block my credit card",
        "How do I activate my new card?",
        "I need a replacement card",
        "My card was stolen",
        
        # Complaint
        "I have a complaint",
        "This service is terrible",
        "I'm not satisfied with your service",
        "I want to file a complaint",
        "There's a problem with my account",
        
        # General Question
        "What are your business hours?",
        "Where is your nearest branch?",
        "How do I contact customer service?",
        "Do you have a mobile app?",
        "What services do you offer?",
    ]
    
    labels = [
        # Account Inquiry (5)
        "account_inquiry", "account_inquiry", "account_inquiry",
        "account_inquiry", "account_inquiry",
        
        # Transaction History (5)
        "transaction_history", "transaction_history", "transaction_history",
        "transaction_history", "transaction_history",
        
        # Payment Request (5)
        "payment_request", "payment_request", "payment_request",
        "payment_request", "payment_request",
        
        # Balance Check (5)
        "balance_check", "balance_check", "balance_check",
        "balance_check", "balance_check",
        
        # Loan Inquiry (5)
        "loan_inquiry", "loan_inquiry", "loan_inquiry",
        "loan_inquiry", "loan_inquiry",
        
        # Card Management (5)
        "card_management", "card_management", "card_management",
        "card_management", "card_management",
        
        # Complaint (5)
        "complaint", "complaint", "complaint",
        "complaint", "complaint",
        
        # General Question (5)
        "general_question", "general_question", "general_question",
        "general_question", "general_question",
    ]
    
    return texts, labels


def main():
    """Main training function."""
    logger.info("Starting intent classifier training...")
    
    # Create sample dataset
    texts, labels = create_sample_dataset()
    logger.info(f"Created dataset with {len(texts)} examples")
    
    # Initialize and train classifier
    classifier = IntentClassifier()
    metrics = classifier.train(texts, labels)
    
    # Print metrics
    logger.info("Training Metrics:")
    logger.info(f"Accuracy: {metrics['accuracy']:.4f}")
    logger.info(f"Training samples: {metrics['num_training_samples']}")
    logger.info(f"Test samples: {metrics['num_test_samples']}")
    
    # Save model
    model_dir = Path(__file__).parent / "model"
    classifier.save(model_dir)
    
    # Test predictions
    test_texts = [
        "What's my balance?",
        "I want to make a payment",
        "Show me my transactions"
    ]
    
    logger.info("\nTest Predictions:")
    for text in test_texts:
        intent, confidence = classifier.predict(text)
        logger.info(f"Text: '{text}'")
        logger.info(f"Intent: {intent}, Confidence: {confidence:.4f}\n")
    
    logger.info("Training complete!")


if __name__ == "__main__":
    main()
