from typing import Callable, Dict
import inspect

TOOLS: Dict[str, Callable] = {}

def register_tool(name: str):
    def decorator(func: Callable):
        if name in TOOLS:
            print(f"[registry] Warning: overriding existing tool '{name}'")
        TOOLS[name] = func
        print(f"[registry] Registered tool: {name}")
        return func
    return decorator

def get_tool(name: str) -> Callable | None:
    return TOOLS.get(name)

def list_tools():
    return list(TOOLS.keys())

async def execute_tool(name: str, params: dict):
    func = get_tool(name)
    if not func:
        raise Exception(f"Tool {name} not found")
    if inspect.iscoroutinefunction(func):
        return await func(**params)
    return func(**params)
