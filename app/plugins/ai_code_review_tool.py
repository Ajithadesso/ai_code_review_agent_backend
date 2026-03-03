# from app.registry import register_tool
# from openai import AsyncOpenAI
# import os
# from dotenv import load_dotenv

# load_dotenv()

# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# AI_BASE_URL = os.getenv("AI_BASE_URL")
# MODEL_NAME = os.getenv("MODEL_NAME", "gpt-oss-120b-sovereign")

# client = AsyncOpenAI(
#     api_key=OPENAI_API_KEY,
#     base_url=AI_BASE_URL,
# )

# @register_tool("ai_code_review")
# async def ai_code_review(path: str, repo_summary: dict | None = None, focus: str | None = None):
#     """
#     Pro-level AI code review, returning structured JSON-like feedback.
#     - focus can be: 'general', 'performance', 'security', 'readability', etc.
#     """

#     import os
#     import textwrap
#     import json
#     # from app.registry import register_tool
#     from openai import AsyncOpenAI
#     import os
#     from dotenv import load_dotenv

#     load_dotenv()

#     OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
#     AI_BASE_URL = os.getenv("AI_BASE_URL")
#     MODEL_NAME = os.getenv("MODEL_NAME", "gpt-oss-120b-sovereign")

#     client = AsyncOpenAI(
#         api_key=OPENAI_API_KEY,
#         base_url=AI_BASE_URL,
#     )

#     # 1) Collect important code snippets (not entire repo)
#     code_samples = []
#     max_files = 30
#     max_chars_per_file = 4000

#     interesting_exts = (".py", ".js", ".ts", ".tsx", ".java", ".kt", ".cs", ".go", ".rb", ".php")

#     for root, _, files in os.walk(path):
#         for f in files:
#             if len(code_samples) >= max_files:
#                 break
#             if not f.endswith(interesting_exts):
#                 continue

#             full_path = os.path.join(root, f)
#             rel_path = os.path.relpath(full_path, path)
#             try:
#                 with open(full_path, encoding="utf-8", errors="ignore") as file:
#                     content = file.read(max_chars_per_file)
#             except Exception:
#                 continue

#             code_samples.append({
#                 "path": rel_path,
#                 "content": content
#             })

#     # 2) Build prompt
#     focus_text = focus or "general code review, including correctness, readability, architecture, performance, and security"
#     summary_text = json.dumps(repo_summary or {}, indent=2)[:6000]

#     # We instruct the model to answer in a structured JSON style.
#     system_prompt = textwrap.dedent(f"""
#     You are a senior principal engineer performing a deep code review.
#     You analyze multi-language monorepos, identify design issues, performance problems,
#     security risks, and provide concrete, actionable suggestions.

#     Respond in valid JSON only, using this shape:

#     {{
#       "high_level_overview": string,
#       "architecture": {{
#         "description": string,
#         "layers": [string],
#         "concerns": [string]
#       }},
#       "code_quality": {{
#         "strengths": [string],
#         "issues": [
#           {{
#             "id": string,
#             "severity": "low" | "medium" | "high" | "critical",
#             "file": string,
#             "line_range": string | null,
#             "summary": string,
#             "details": string,
#             "suggested_fix": string
#           }}
#         ]
#       }},
#       "performance": {{
#         "issues": [
#           {{
#             "id": string,
#             "severity": "low" | "medium" | "high" | "critical",
#             "file": string,
#             "line_range": string | null,
#             "summary": string,
#             "details": string,
#             "suggested_fix": string
#           }}
#         ]
#       }},
#       "security": {{
#         "issues": [
#           {{
#             "id": string,
#             "severity": "low" | "medium" | "high" | "critical",
#             "file": string,
#             "line_range": string | null,
#             "summary": string,
#             "details": string,
#             "suggested_fix": string
#           }}
#         ]
#       }},
#       "best_practices": {{
#         "observations": [string],
#         "recommendations": [string]
#       }},
#       "overall_recommendation": string
#     }}

#     Do NOT include any text outside of the JSON.
#     """)

#     samples_text = []
#     for sample in code_samples:
#         samples_text.append(
#             f"// FILE: {sample['path']}\n{sample['content']}"
#         )

#     user_prompt = textwrap.dedent(f"""
#     Review the following codebase with focus: {focus_text}.

#     == REPO SUMMARY ==
#     {summary_text}

#     == CODE SAMPLES ==
#     {textwrap.dedent("\n\n".join(samples_text))}
#     """)
    


#     # 3) Call LLM
#     response = await client.chat.completions.create(
#         model=MODEL_NAME,
#         messages=[
#             {"role": "system", "content": system_prompt},
#             {"role": "user", "content": user_prompt},
#         ],
#         max_tokens=1500,
#         temperature=0.2,
#     )

#     content = response.choices[0].message.content

#     # 4) Try to parse JSON for safety
#     try:
#         parsed = json.loads(content)
#         return {"review": parsed}
#     except Exception:
#         # Fallback: return raw text
#         return {"review_raw": content}



# @register_tool("ai_code_review")
# async def ai_code_review(path: str, repo_summary: dict | None = None, focus: str | None = None):
#     """
#     Pro-level AI code review, returning structured JSON-like feedback.
#     - focus can be: 'general', 'performance', 'security', 'readability', etc.
#     """

#     import os
#     import textwrap
#     import json
#     # from app.registry import register_tool
#     from openai import AsyncOpenAI
#     import os
#     from dotenv import load_dotenv

#     load_dotenv()

#     OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
#     AI_BASE_URL = os.getenv("AI_BASE_URL")
#     MODEL_NAME = os.getenv("MODEL_NAME", "gpt-oss-120b-sovereign")

#     client = AsyncOpenAI(
#         api_key=OPENAI_API_KEY,
#         base_url=AI_BASE_URL,
#     )

#     # 1) Collect important code snippets (not entire repo)
#     code_samples = []
#     max_files = 30
#     max_chars_per_file = 4000

#     interesting_exts = (".py", ".js", ".ts", ".tsx", ".java", ".kt", ".cs", ".go", ".rb", ".php")

#     for root, _, files in os.walk(path):
#         for f in files:
#             if len(code_samples) >= max_files:
#                 break
#             if not f.endswith(interesting_exts):
#                 continue

#             full_path = os.path.join(root, f)
#             rel_path = os.path.relpath(full_path, path)
#             try:
#                 with open(full_path, encoding="utf-8", errors="ignore") as file:
#                     content = file.read(max_chars_per_file)
#             except Exception:
#                 continue

#             code_samples.append({
#                 "path": rel_path,
#                 "content": content
#             })

#     # 2) Build prompt
#     focus_text = focus or "general code review, including correctness, readability, architecture, performance, and security"
#     summary_text = json.dumps(repo_summary or {}, indent=2)[:6000]

#     system_prompt = textwrap.dedent("""
#         You are a senior principal engineer performing a deep code review for production readiness.
#         You MUST identify:
#         - security issues (including subtle or potential vulnerabilities),
#         - performance problems or inefficiencies,
#         - code quality and maintainability issues,
#         - missing or weak documentation,
#         - opportunities for refactoring and simplification.

#         Respond in valid JSON only, using this shape:

#         {
#         "high_level_overview": string,
#         "architecture": {
#             "description": string,
#             "layers": [string],
#             "components": [string],
#             "patterns": [string],
#             "concerns": [string]
#         },
#         "code_quality": {
#             "strengths": [string],
#             "issues": [
#             {
#                 "id": string,
#                 "severity": "low" | "medium" | "high" | "critical",
#                 "file": string,
#                 "line_range": string | null,
#                 "summary": string,
#                 "details": string,
#                 "suggested_fix": string
#             }
#             ]
#         },
#         "performance": {
#             "issues": [
#             {
#                 "id": string,
#                 "severity": "low" | "medium" | "high" | "critical",
#                 "file": string,
#                 "line_range": string | null,
#                 "summary": string,
#                 "details": string,
#                 "suggested_fix": string
#             }
#             ]
#         },
#         "security": {
#             "issues": [
#             {
#                 "id": string,
#                 "severity": "low" | "medium" | "high" | "critical",
#                 "file": string,
#                 "line_range": string | null,
#                 "summary": string,
#                 "details": string,
#                 "suggested_fix": string
#             }
#             ]
#         },
#         "best_practices": {
#             "observations": [string],
#             "recommendations": [string]
#         },
#         "overall_recommendation": string
#         }

#         IMPORTANT:
#         - ALWAYS provide at least one issue in each of code_quality, performance, and security (use low severity if necessary).
#         - Prefer being slightly overly strict rather than lenient.
#         - Do NOT include any text outside of the JSON.
#         """)


#     # 3) Call LLM
#     response = await client.chat.completions.create(
#         model=MODEL_NAME,
#         messages=[
#             {"role": "system", "content": system_prompt},
#             {"role": "user", "content": user_prompt},
#         ],
#         max_tokens=1500,
#         temperature=0.2,
#     )

#     content = response.choices[0].message.content

#     # 4) Try to parse JSON for safety
#     try:
#         parsed = json.loads(content)
#         return {"review": parsed}
#     except Exception:
#         # Fallback: return raw text
#         return {"review_raw": content}

# app/plugins/ai_code_review_tool.py
# import os
# import sys
# import json
# import textwrap
# from pathlib import Path
# # # Ensure project root (backend/) is on sys.path
# # # so "import app.config" works

# PROJECT_ROOT = Path(__file__).resolve().parents[2]
# if str(PROJECT_ROOT) not in sys.path:
#     sys.path.insert(0, str(PROJECT_ROOT))
# from app.registry import register_tool
# from app.config import settings


# @register_tool("ai_code_review")
# async def ai_code_review(path: str, repo_summary: dict | None = None, focus: str | None = None):
#     """
#     Pro-level AI code review, returning structured JSON-like feedback.
#     - focus can be: 'general', 'performance', 'security', 'readability', etc.
#     """

#     import os
#     import textwrap
#     import json
#     import os
#     from openai import AsyncOpenAI
#     from dotenv import load_dotenv

#     load_dotenv()

#     OPENAI_API_KEY = settings.AI_API_KEY  ##os.getenv("OPENAI_API_KEY")
#     AI_BASE_URL = settings.AI_BASE_URL  ##os.getenv("AI_BASE_URL")
#     MODEL_NAME = "llama-3-3-70b-sovereign"

#     if not OPENAI_API_KEY:
#         # Avoid weird crashes if key missing
#         return {"review_raw": "OPENAI_API_KEY is not set; cannot run ai_code_review."}

#     client = AsyncOpenAI(
#         api_key=OPENAI_API_KEY,
#         base_url=AI_BASE_URL,
#     )

#     # 1) Collect important code snippets (not entire repo)
#     code_samples = []
#     max_files = 25          # reduce to avoid huge context
#     max_chars_per_file = 3000

#     interesting_exts = (".py", ".js", ".ts", ".tsx", ".java", ".kt", ".cs", ".go", ".rb", ".php", ".dart")

#     for root, _, files in os.walk(path):
#         for f in files:
#             if len(code_samples) >= max_files:
#                 break
#             if not f.endswith(interesting_exts):
#                 continue

#             full_path = os.path.join(root, f)
#             rel_path = os.path.relpath(full_path, path)
#             try:
#                 with open(full_path, encoding="utf-8", errors="ignore") as file:
#                     content = file.read(max_chars_per_file)
#             except Exception:
#                 continue

#             code_samples.append({
#                 "path": rel_path,
#                 "content": content
#             })

#     focus_text = focus or "general code review, including correctness, readability, architecture, performance, and security"

#     summary_text = ""
#     try:
#         summary_text = json.dumps(repo_summary or {}, indent=2)[:4000]
#     except Exception:
#         summary_text = ""

#     system_prompt = textwrap.dedent("""
#     You are a senior principal engineer performing a deep code review for production readiness.
#     You MUST identify:
#     - security issues (including subtle or potential vulnerabilities),
#     - performance problems or inefficiencies,
#     - code quality and maintainability issues,
#     - missing or weak documentation,
#     - opportunities for refactoring and simplification.

#     Respond in valid JSON only, using this shape:

#     {
#       "high_level_overview": string,
#       "architecture": {
#         "description": string,
#         "layers": [string],
#         "components": [string],
#         "patterns": [string],
#         "concerns": [string]
#       },
#       "code_quality": {
#         "strengths": [string],
#         "issues": [
#           {
#             "id": string,
#             "severity": "low" | "medium" | "high" | "critical",
#             "file": string,
#             "line_range": string | null,
#             "summary": string,
#             "details": string,
#             "suggested_fix": string
#           }
#         ]
#       },
#       "performance": {
#         "issues": [
#           {
#             "id": string,
#             "severity": "low" | "medium" | "high" | "critical",
#             "file": string,
#             "line_range": string | null,
#             "summary": string,
#             "details": string,
#             "suggested_fix": string
#           }
#         ]
#       },
#       "security": {
#         "issues": [
#           {
#             "id": string,
#             "severity": "low" | "medium" | "high" | "critical",
#             "file": string,
#             "line_range": string | null,
#             "summary": string,
#             "details": string,
#             "suggested_fix": string
#           }
#         ]
#       },
#       "best_practices": {
#         "observations": [string],
#         "recommendations": [string]
#       },
#       "overall_recommendation": string
#     }

#     IMPORTANT:
#     - ALWAYS provide at least one issue in each of code_quality, performance, and security (use low severity if necessary).
#     - Prefer being slightly overly strict rather than lenient.
#     - Do NOT include any text outside of the JSON.
#     """)

#     samples_text = []
#     for sample in code_samples:
#         samples_text.append(
#             f"// FILE: {sample['path']}\n{sample['content']}"
#         )

#     user_prompt = textwrap.dedent(f"""
#     Review the following codebase with focus: {focus_text}.

#     == REPO SUMMARY ==
#     {summary_text}

#     == CODE SAMPLES ==
#     {textwrap.dedent("\\n\\n".join(samples_text))}
#     """)

#     try:
#         response = await client.chat.completions.create(
#             model=MODEL_NAME,
#             messages=[
#                 {"role": "system", "content": system_prompt},
#                 {"role": "user", "content": user_prompt},
#             ],
#             max_tokens=1500,
#             temperature=0.2,
#         )
#     except Exception as e:
#         # Avoid killing worker if LLM fails
#         return {"review_raw": f"LLM call failed in ai_code_review: {e}"}

#     content = response.choices[0].message.content

#     try:
#         parsed = json.loads(content)
#         return {"review": parsed}
#     except Exception:
#         # Fallback: return raw text
#         return {"review_raw": content}

# plugins/ai_code_review_tool.py
# from app.registry import register_tool
# from dotenv import load_dotenv
# from openai import AsyncOpenAI
# from app.config import settings
import asyncio
import os
import sys
import json
import textwrap
from pathlib import Path

# Ensure project root (backend/) is on sys.path
# so "import app.config" works
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv
from openai import OpenAI
from app.config import settings
import asyncio

print("DEBUG AI CONFIG:",
      "AI_API_KEY prefix:", settings.AI_API_KEY[:8] + "...",
      "AI_BASE_URL:", settings.AI_BASE_URL,
      "MODEL_NAME:", settings.MODEL_NAME,
      file=sys.stderr)



load_dotenv()

OPENAI_API_KEY = settings.AI_API_KEY  ##os.getenv("OPENAI_API_KEY")
AI_BASE_URL = settings.AI_BASE_URL  ##os.getenv("AI_BASE_URL")
MODEL_NAME = "llama-3-3-70b-sovereign"
# os.getenv("MODEL_NAME", "gpt-oss-120b-sovereign")


async def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Missing path argument"}))
        return



    repo_path = sys.argv[1]
    repo_summary_json = sys.argv[2] if len(sys.argv) > 2 else "{}"

    try:
        repo_summary = json.loads(repo_summary_json)
    except Exception:
        repo_summary = {}

    if not OPENAI_API_KEY:
        print(json.dumps({"review_raw": "OPENAI_API_KEY not set"}))
        return

    client = OpenAI(api_key=OPENAI_API_KEY, base_url=AI_BASE_URL)

    # Collect samples
    code_samples = []
    max_files = 25
    max_chars_per_file = 3000
    interesting_exts = (
        ".py", ".js", ".ts", ".tsx", ".java", ".kt",
        ".cs", ".go", ".rb", ".php", ".dart"
    )

    import os as _os
    for root, _, files in _os.walk(repo_path):
        for f in files:
            if len(code_samples) >= max_files:
                break
            if not f.endswith(interesting_exts):
                continue
            full_path = _os.path.join(root, f)
            rel_path = _os.path.relpath(full_path, repo_path)
            try:
                with open(full_path, encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(max_chars_per_file)
            except Exception:
                continue
            code_samples.append({"path": rel_path, "content": content})

    system_prompt = textwrap.dedent("""
    You are a senior principal engineer performing a deep code review for production readiness.
    You MUST identify:
      - security issues,
      - performance problems,
      - code quality / maintainability issues,
      - missing documentation,
      - refactoring opportunities.

    Respond in valid JSON only, using this shape:

    {
      "high_level_overview": string,
      "architecture": {
        "description": string,
        "layers": [string],
        "components": [string],
        "patterns": [string],
        "concerns": [string]
      },
      "code_quality": {
        "strengths": [string],
        "issues": [
          {
            "id": string,
            "severity": "low" | "medium" | "high" | "critical",
            "file": string,
            "line_range": string | null,
            "summary": string,
            "details": string,
            "suggested_fix": string
          }
        ]
      },
      "performance": { "issues": [ { ... same fields ... } ] },
      "security": { "issues": [ { ... same fields ... } ] },
      "best_practices": {
        "observations": [string],
        "recommendations": [string]
      },
      "overall_recommendation": string
    }

    IMPORTANT:
    - ALWAYS provide at least one issue in each of code_quality, performance, and security.
    - Do NOT include any text outside of the JSON.
    """)

    samples_text = "\n\n".join(
        f"// FILE: {s['path']}\n{s['content']}" for s in code_samples
    )
    summary_text = json.dumps(repo_summary, indent=2)[:4000]

    user_prompt = textwrap.dedent(f"""
    Review the following codebase.

    == REPO SUMMARY ==
    {summary_text}

    == CODE SAMPLES ==
    {samples_text}
    """)

    try:
        resp = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            max_tokens=1500,
            temperature=0.2,
        )
        content = resp.choices[0].message.content
    except Exception as e:
        print(json.dumps({"review_raw": f"LLM call failed: {e}"}))
        return

    try:
        parsed = json.loads(content)
        print(json.dumps({"review": parsed}))
    except Exception:
        print(json.dumps({"review_raw": content}))


if __name__ == "__main__":
    asyncio.run(main())

