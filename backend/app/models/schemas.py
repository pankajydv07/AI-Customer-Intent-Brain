"""
Pydantic models for API requests and responses.
"""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum


class IntentType(str, Enum):
    """Customer intent categories."""
    ACCOUNT_INQUIRY = "account_inquiry"
    TRANSACTION_HISTORY = "transaction_history"
    PAYMENT_REQUEST = "payment_request"
    BALANCE_CHECK = "balance_check"
    LOAN_INQUIRY = "loan_inquiry"
    CARD_MANAGEMENT = "card_management"
    COMPLAINT = "complaint"
    GENERAL_QUESTION = "general_question"
    UNKNOWN = "unknown"


class MessageRole(str, Enum):
    """Message role in conversation."""
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class Message(BaseModel):
    """Single message in a conversation."""
    role: MessageRole
    content: str
    timestamp: Optional[datetime] = Field(default_factory=datetime.utcnow)


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    message: str = Field(..., description="User's message")
    conversation_id: Optional[str] = Field(None, description="Conversation ID for context")
    user_id: Optional[str] = Field(None, description="User identifier")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)


class IntentClassificationResult(BaseModel):
    """Result of intent classification."""
    intent: IntentType
    confidence: float = Field(..., ge=0.0, le=1.0)
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)


class RAGContext(BaseModel):
    """Retrieved context from RAG system."""
    documents: List[str]
    sources: List[str]
    relevance_scores: List[float]


class ToolExecutionResult(BaseModel):
    """Result of tool execution."""
    tool_name: str
    success: bool
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    message: str
    intent: IntentClassificationResult
    rag_context: Optional[RAGContext] = None
    tool_results: Optional[List[ToolExecutionResult]] = None
    conversation_id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class IntentRequest(BaseModel):
    """Request for intent classification only."""
    text: str = Field(..., description="Text to classify")


class EmbeddingRequest(BaseModel):
    """Request for generating embeddings."""
    texts: List[str] = Field(..., description="Texts to embed")


class EmbeddingResponse(BaseModel):
    """Response with embeddings."""
    embeddings: List[List[float]]
    model: str


class DocumentIngestRequest(BaseModel):
    """Request to ingest documents for RAG."""
    documents: List[str] = Field(..., description="Documents to ingest")
    metadata: Optional[List[Dict[str, Any]]] = None
    collection_name: str = Field(default="knowledge_base")


class DocumentIngestResponse(BaseModel):
    """Response after document ingestion."""
    num_documents: int
    collection_name: str
    success: bool
    message: str


class ToolRequest(BaseModel):
    """Request for tool execution."""
    tool_name: str
    parameters: Dict[str, Any]
    user_id: Optional[str] = None


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    environment: str
    debug: bool
    timestamp: datetime = Field(default_factory=datetime.utcnow)
