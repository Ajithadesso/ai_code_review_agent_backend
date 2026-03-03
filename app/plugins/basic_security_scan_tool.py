from app.registry import register_tool
import os
import time
from datetime import datetime

@register_tool("basic_security_scan")
async def basic_security_scan(path: str):
    start_time = time.perf_counter()
    secrets_found = []

    for root, _, files in os.walk(path):
        for file in files:
            try:
                with open(
                    os.path.join(root, file),
                    "r",
                    encoding="utf-8",
                    errors="ignore",
                ) as f:
                    content = f.read()
                    if "API_KEY" in content:
                        secrets_found.append(os.path.join(root, file))
            except Exception:
                continue

    duration = round(time.perf_counter() - start_time, 4)
    return {
        "secrets_found": secrets_found,
        "count": len(secrets_found),
        "execution_time_seconds": duration,
        "executed_at": datetime.utcnow().isoformat() + "Z",
    }
