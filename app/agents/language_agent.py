# app/agents/language_agent.py
from app.agents.base_agent import BaseAgent

LANGUAGE_TOOL_MAP = {
    "python": ["python_count_lines"],
    "javascript": ["js_count_lines"],
    "java": ["java_count_lines"],
    ".net": ["dotnet_count_lines"],
    "dart": ["dart_count_lines"],
    # later: "python": ["python_count_lines", "bandit_scan", "mypy_check"], etc.
}

class LanguageAgent(BaseAgent):
    async def analyze_languages(self, repo_path: str, detected_extensions: list[str]) -> dict:
        """
        Use detected file extensions to decide which language-specific tools to run.
        Returns a dict keyed by language name with metrics & findings.
        """
        lang_results: dict = {}

        # very simple mapping from extension to language key
        ext_to_lang = {
            ".py": "python",
            ".js": "javascript",
            ".ts": "javascript",
            ".tsx": "javascript",
            ".java": "java",
            ".cs": ".net",
            ".dart": "dart",
        }

        langs_present: set[str] = set()
        for ext in detected_extensions:
            lang = ext_to_lang.get(ext)
            if lang:
                langs_present.add(lang)

        for lang in langs_present:
            lang_result = {"language": lang, "tools": {}}
            for tool_name in LANGUAGE_TOOL_MAP.get(lang, []):
                try:
                    tool_output = await self.call_tool(tool_name, {"path": repo_path})
                    lang_result["tools"][tool_name] = tool_output
                except Exception as e:
                    lang_result["tools"][tool_name] = {"error": str(e)}
            lang_results[lang] = lang_result

        return lang_results
