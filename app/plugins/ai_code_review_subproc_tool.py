from app.registry import register_tool
import subprocess
import json
from pathlib import Path

@register_tool("ai_code_review")
async def ai_code_review(path: str, repo_summary: dict | None = None, focus: str | None = None):
    """
    AI code review executed in a separate process, so crashes do not bring down the worker.
    """
    # Project root: .../ (two levels above app/plugins)
     # project_root = backend/ (directory that contains app/ and agents/)
    project_root = Path(__file__).resolve().parents[2]

    # Your script currently lives in backend/agents/ai_code_review_tool.py
    script_path = project_root/ "app" / "plugins" / "ai_code_review_tool.py"

    repo_summary_json = json.dumps(repo_summary or {})

    try:
        proc = subprocess.run(
            ["python", str(script_path), path, repo_summary_json],
            capture_output=True,
            text=True,
            timeout=300,  # hard timeout
        )
    except subprocess.TimeoutExpired:
        return {"review_raw": "ai_code_review subprocess timed out."}
    except Exception as e:
        return {"review_raw": f"ai_code_review subprocess failed to start: {e}"}

    if proc.returncode != 0:
        # subprocess crashed or non-zero exit (including segfault)
        return {
            "review_raw": f"ai_code_review subprocess exited with {proc.returncode}: {proc.stderr}"
        }

    try:
        out = json.loads(proc.stdout.strip() or "{}")
        return out
    except Exception:
        return {"review_raw": proc.stdout}
