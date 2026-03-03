from app.registry import register_tool
from openai import AsyncOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
AI_BASE_URL = os.getenv("AI_BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-oss-120b-sovereign")

client = AsyncOpenAI(
    api_key=API_KEY,
    base_url=AI_BASE_URL,
)

@register_tool("ai_code_analysis")
async def ai_code_analysis(path: str):
    """
    Analyzes a repo using LLM, returns structured code analysis.
    """
    code_texts = []
    max_files = 50

    for root, _, files in os.walk(path):
        for f in files:
            if f.endswith((".py", ".js", ".dart", ".java", ".cs")):
                if len(code_texts) >= max_files:
                    break
                full_path = os.path.join(root, f)
                try:
                    with open(full_path, encoding="utf-8", errors="ignore") as file:
                        snippet = file.read()
                        code_texts.append(f"// FILE: {full_path}\n{snippet}")
                except Exception:
                    continue

    context = "\n\n".join(code_texts)

    prompt = (
        "You are an expert codebase analyzer. "
        "Given the following multi-language repo content, produce a structured analysis including:\n"
        "1) High-level architecture\n"
        "2) Main modules and responsibilities\n"
        "3) Potential issues / code smells\n"
        "4) Suggestions for improvement\n\n"
        "Code:\n"
        f"{context}"
    )

    response = await client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are an AI code analyzer."},
            {"role": "user", "content": prompt},
        ],
        max_tokens=1000,
    )

    return {"report": response.choices[0].message.content}
