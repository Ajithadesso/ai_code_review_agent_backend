from app.registry import execute_tool

class BaseAgent:
    async def call_tool(self, tool_name: str, params: dict):
        return await execute_tool(tool_name, params)
