from app.registry import register_tool
from openai import AsyncOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
AI_BASE_URL = os.getenv("AI_BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-oss-120b-sovereign")

client = AsyncOpenAI(
    api_key=OPENAI_API_KEY,
    base_url=AI_BASE_URL,
)

@register_tool("ai_summary")
async def ai_summary(report: dict):
    summary_prompt = (
        "Summarize this repository analysis in a clear, concise way for a tech lead. "
        "Highlight key metrics, security findings, and overall code quality.\n\n"
        f"{report}"
    )
    response = await client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": summary_prompt}],
        max_tokens=300,
    )
    return {"summary": response.choices[0].message.content}
