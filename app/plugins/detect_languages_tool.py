from app.registry import register_tool
import os

@register_tool("detect_languages")
async def detect_languages(path: str):
    extensions = set()
    for root, _, files in os.walk(path):
        for f in files:
            ext = os.path.splitext(f)[1].lower()
            if ext:
                extensions.add(ext)
    return {"extensions": sorted(list(extensions))}
