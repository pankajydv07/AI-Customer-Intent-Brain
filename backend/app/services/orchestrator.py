"""
LLM Orchestration Service.
Coordinates intent classification, RAG retrieval, tool execution, and LLM response generation.
"""
import logging
from typing import Dict, Any, Optional, List
import json
from openai import OpenAI

from backend.app.config import settings
from backend.app.services.intent_service import get_intent_service
from backend.app.services.rag_service import get_rag_service
from backend.app.services.fintech_tools import get_fintech_tools
from backend.app.models.schemas import (
    IntentClassificationResult,
    RAGContext,
    ToolExecutionResult,
    IntentType
)

logger = logging.getLogger(__name__)


class LLMOrchestrator:
    """Orchestrates the entire AI customer service flow."""
    
    def __init__(self):
        """Initialize the orchestrator."""
        self.intent_service = get_intent_service()
        self.rag_service = get_rag_service()
        self.fintech_tools = get_fintech_tools()
        self.client = None
        self._initialize_client()
    
    def _initialize_client(self) -> None:
        """Initialize OpenAI client."""
        try:
            if settings.openai_api_key and settings.openai_api_key != "ADD_KEY_HERE":
                self.client = OpenAI(api_key=settings.openai_api_key)
                logger.info("LLM orchestrator initialized with OpenAI")
            else:
                logger.warning("OpenAI API key not set. LLM features will not work.")
        except Exception as e:
            logger.error(f"Error initializing LLM orchestrator: {e}")
    
    async def process_message(
        self,
        message: str,
        user_id: Optional[str] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> Dict[str, Any]:
        """
        Process a user message through the complete pipeline.
        
        Args:
            message: User's message
            user_id: Optional user identifier
            conversation_history: Optional conversation history
            
        Returns:
            Complete response with intent, RAG context, tool results, and LLM response
        """
        logger.info(f"Processing message: {message[:50]}...")
        
        # Step 1: Classify intent
        intent_result = self.intent_service.classify(message)
        intent = intent_result["intent"]
        confidence = intent_result["confidence"]
        
        logger.info(f"Intent: {intent}, Confidence: {confidence:.2f}")
        
        # Step 2: Retrieve relevant context from RAG
        rag_context = await self.rag_service.search(message, limit=3)
        
        # Step 3: Execute tools based on intent
        tool_results = await self._execute_tools_for_intent(
            intent,
            message,
            user_id
        )
        
        # Step 4: Generate LLM response
        llm_response = await self._generate_llm_response(
            message,
            intent,
            rag_context,
            tool_results,
            conversation_history
        )
        
        return {
            "message": llm_response,
            "intent": IntentClassificationResult(
                intent=IntentType(intent),
                confidence=confidence,
                metadata={}
            ),
            "rag_context": RAGContext(**rag_context) if rag_context["documents"] else None,
            "tool_results": tool_results
        }
    
    async def _execute_tools_for_intent(
        self,
        intent: str,
        message: str,
        user_id: Optional[str]
    ) -> List[ToolExecutionResult]:
        """
        Execute appropriate tools based on intent.
        
        Args:
            intent: Classified intent
            message: User message
            user_id: User identifier
            
        Returns:
            List of tool execution results
        """
        results = []
        
        if not user_id:
            user_id = "demo_user"
        
        try:
            if intent == "balance_check" or intent == "account_inquiry":
                result = await self.fintech_tools.get_account_balance(user_id)
                results.append(ToolExecutionResult(
                    tool_name="get_account_balance",
                    success=True,
                    result=result
                ))
            
            elif intent == "transaction_history":
                result = await self.fintech_tools.get_transaction_history(user_id)
                results.append(ToolExecutionResult(
                    tool_name="get_transaction_history",
                    success=True,
                    result=result
                ))
            
            elif intent == "loan_inquiry":
                # Extract loan amount from message (simplified)
                result = await self.fintech_tools.check_loan_eligibility(user_id, 10000)
                results.append(ToolExecutionResult(
                    tool_name="check_loan_eligibility",
                    success=True,
                    result=result
                ))
            
            elif intent == "card_management":
                # Check if blocking card
                if any(word in message.lower() for word in ["lost", "stolen", "block"]):
                    result = await self.fintech_tools.block_card(user_id, "CARD123")
                    results.append(ToolExecutionResult(
                        tool_name="block_card",
                        success=True,
                        result=result
                    ))
        
        except Exception as e:
            logger.error(f"Error executing tools: {e}")
            results.append(ToolExecutionResult(
                tool_name="unknown",
                success=False,
                error=str(e)
            ))
        
        return results
    
    async def _generate_llm_response(
        self,
        message: str,
        intent: str,
        rag_context: Dict[str, Any],
        tool_results: List[ToolExecutionResult],
        conversation_history: Optional[List[Dict[str, str]]]
    ) -> str:
        """
        Generate LLM response using all available context.
        
        Args:
            message: User message
            intent: Classified intent
            rag_context: Retrieved context
            tool_results: Tool execution results
            conversation_history: Conversation history
            
        Returns:
            Generated response
        """
        if not self.client:
            return "I apologize, but the AI service is currently unavailable. Please check your API key configuration."
        
        try:
            # Build context for LLM
            context_parts = []
            
            # Add RAG context
            if rag_context and rag_context.get("documents"):
                context_parts.append("Knowledge Base Context:")
                for doc in rag_context["documents"][:2]:
                    context_parts.append(f"- {doc}")
            
            # Add tool results
            if tool_results:
                context_parts.append("\nTool Results:")
                for result in tool_results:
                    if result.success:
                        context_parts.append(f"- {result.tool_name}: {json.dumps(result.result)}")
            
            context = "\n".join(context_parts)
            
            # Build messages
            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are a helpful AI customer service assistant for a fintech company. "
                        "Use the provided context and tool results to answer customer questions accurately. "
                        "Be professional, concise, and helpful."
                    )
                }
            ]
            
            # Add conversation history
            if conversation_history:
                messages.extend(conversation_history[-5:])  # Last 5 messages
            
            # Add current context and message
            user_message = f"User Question: {message}\n\n"
            if context:
                user_message += f"Available Context:\n{context}\n\n"
            user_message += "Please provide a helpful response based on the user's question and the available context."
            
            messages.append({
                "role": "user",
                "content": user_message
            })
            
            # Generate response
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            logger.error(f"Error generating LLM response: {e}")
            return f"I apologize, but I encountered an error processing your request: {str(e)}"
    
    def is_ready(self) -> bool:
        """Check if the orchestrator is ready."""
        return (
            self.intent_service.is_ready() and
            self.rag_service.is_ready() and
            self.client is not None
        )


# Global orchestrator instance
_orchestrator: LLMOrchestrator = None


def get_orchestrator() -> LLMOrchestrator:
    """Get the global orchestrator instance."""
    global _orchestrator
    if _orchestrator is None:
        _orchestrator = LLMOrchestrator()
    return _orchestrator
