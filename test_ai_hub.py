# test_ai_hub.py
import asyncio
import sys

from app.config import settings
from openai import AsyncOpenAI


async def main():
    print("=== TEST ADESSO AI HUB CONFIG ===", file=sys.stderr)
    print("OPENAI_API_KEY prefix:", (settings.AI_API_KEY or "")[:10] + "...", file=sys.stderr)
    print("AI_BASE_URL:", settings.AI_BASE_URL, file=sys.stderr)
    print("MODEL_NAME:", settings.MODEL_NAME, file=sys.stderr)

    if not settings.AI_API_KEY or not settings.AI_BASE_URL:
        print("ERROR: AI_API_KEY or AI_BASE_URL not set", file=sys.stderr)
        return

    client = AsyncOpenAI(
        api_key=settings.AI_API_KEY,
        base_url=settings.AI_BASE_URL,
    )

    try:
        resp = await client.chat.completions.create(
            model=settings.MODEL_NAME,
            messages=[{"role": "user", "content": "Say 'hello'"}],
            max_tokens=10,
        )
        print("SUCCESS:", resp.choices[0].message.content, file=sys.stderr)
    except Exception as e:
        print("ERROR:", repr(e), file=sys.stderr)


if __name__ == "__main__":
    asyncio.run(main())
