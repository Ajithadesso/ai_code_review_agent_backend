from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any
from app.registry import execute_tool

mcp_app = FastAPI()

class MCPRequest(BaseModel):
    tool_name: str
    parameters: Dict[str, Any]

@mcp_app.post("/invoke")
async def invoke_tool(request: MCPRequest):
    try:
        result = await execute_tool(request.tool_name, request.parameters)
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}
