import requests
from app.config import settings

class LLMService:
    """
    Example wrapper if you want a separate API that decides which tools to run.
    Currently not used in orchestrator, but kept for extension.
    """

    def __init__(self):
        self.base_url = settings.AI_BASE_URL
        self.api_key = settings.AI_API_KEY
        self.headers = {"Authorization": f"Bearer {self.api_key}"}

    def decide_tools(self, repo_summary: str):
        payload = {
            "model": settings.MODEL_NAME,
            "input": repo_summary,
        }
        print("DEBUG AI CONFIG:",
            "AI_API_KEY prefix:", settings.AI_API_KEY[:8] + "...",
            "AI_BASE_URL:", settings.AI_BASE_URL,
            "MODEL_NAME:", MODEL_NAME,
      file=sys.stderr) 
        response = requests.post(
            f"{self.base_url}/analyze",
            json=payload,
            headers=self.headers,
            timeout=30,
        )
        response.raise_for_status()
        return response.json().get("recommended_tools", [])
