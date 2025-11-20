"""
Tools router - Endpoints for fintech tool execution.
"""
from fastapi import APIRouter, HTTPException
import logging

from backend.app.models.schemas import ToolRequest, ToolExecutionResult
from backend.app.services.fintech_tools import get_fintech_tools

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/execute", response_model=ToolExecutionResult)
async def execute_tool(request: ToolRequest):
    """
    Execute a specific fintech tool.
    
    This endpoint allows direct tool execution for testing and integration.
    """
    try:
        tools = get_fintech_tools()
        
        tool_fn = tools.get_tool(request.tool_name)
        
        if not tool_fn:
            raise HTTPException(
                status_code=404,
                detail=f"Tool '{request.tool_name}' not found"
            )
        
        # Execute tool with parameters
        result = await tool_fn(**request.parameters)
        
        return ToolExecutionResult(
            tool_name=request.tool_name,
            success=True,
            result=result
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error executing tool {request.tool_name}: {e}")
        return ToolExecutionResult(
            tool_name=request.tool_name,
            success=False,
            error=str(e)
        )


@router.get("/list")
async def list_tools():
    """List all available fintech tools."""
    tools = get_fintech_tools()
    
    return {
        "tools": tools.list_tools(),
        "count": len(tools.list_tools())
    }


@router.get("/health")
async def tools_health():
    """Check tools service health."""
    return {
        "status": "healthy"
    }
