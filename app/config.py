import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    # AI_BASE_URL: str = os.getenv("AI_BASE_URL", "https://adesso-ai-hub.3asabc.de/v1")
    # AI_API_KEY: str = os.getenv("OPENAI_API_KEY", "sk-t3bTHp9R8FLvIin_sfWzCg")
    # MODEL_NAME: str = os.getenv("MODEL_NAME", "gpt-oss-120b-sovereign")

    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    AI_BASE_URL: str = os.getenv("AI_BASE_URL")
    AI_API_KEY: str = os.getenv("OPENAI_API_KEY")
    MODEL_NAME: str = os.getenv("MODEL_NAME")

settings = Settings()
