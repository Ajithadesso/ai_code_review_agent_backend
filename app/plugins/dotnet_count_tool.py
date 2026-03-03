from app.registry import register_tool
import os

@register_tool("dotnet_count_lines")
def dotnet_count_lines(path: str):
    total_lines = 0
    file_count = 0

    for root, _, files in os.walk(path):
        for f in files:
            if f.endswith(".cs") or f.endswith(".vb") or f.endswith(".fs"):
                file_count += 1
                with open(os.path.join(root, f), encoding="utf-8", errors="ignore") as file:
                    total_lines += sum(1 for _ in file)

    return {
        "language": ".NET",
        "files": file_count,
        "total_lines": total_lines,
    }
