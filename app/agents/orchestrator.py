# from app.agents.base_agent import BaseAgent

# class OrchestratorAgent:
#     def __init__(self):
#         self.agent = BaseAgent()

#     async def analyze_repo(self, repo_path: str):
#         result: dict = {}

#         # 1) Detect languages
#         try:
#             langs = await self.agent.call_tool("detect_languages", {"path": repo_path})
#             result["languages"] = langs
#         except Exception as e:
#             result["languages_error"] = str(e)

#         # 2) Repo summary (scope, file structure)
#         repo_summary = None
#         try:
#             repo_summary = await self.agent.call_tool("collect_repo_summary", {"path": repo_path})
#             result["repo_summary"] = repo_summary
#         except Exception as e:
#             result["repo_summary_error"] = str(e)

#         # 3) Basic static security (simple pattern scan, optional)
#         try:
#             sec = await self.agent.call_tool("basic_security_scan", {"path": repo_path})
#             result["static_security"] = sec
#         except Exception as e:
#             result["static_security_error"] = str(e)

#         # 4) AI code review (pro-level code review)
#         try:
#             review = await self.agent.call_tool(
#                 "ai_code_review",
#                 {"path": repo_path, "repo_summary": repo_summary, "focus": "general"}
#             )
#             result["ai_code_review"] = review
#         except Exception as e:
#             result["ai_code_review_error"] = str(e)

#         # 5) AI summary (optional high-level summary for UI)
#         try:
#             summary = await self.agent.call_tool("ai_summary", {"report": result})
#             result["summary"] = summary
#         except Exception:
#             pass

#         return result

import logging
from app.agents.base_agent import BaseAgent
from app.agents.language_agent import LanguageAgent

logger = logging.getLogger(__name__)

class OrchestratorAgent:
    def __init__(self):
        self.agent = BaseAgent()
        self.language_agent = LanguageAgent()

    async def analyze_repo(self, repo_path: str):
        """
        Runs a multi-step, multi-agent workflow and returns a structured report
        that frontend can use for a rich dashboard.
        """
        result: dict = {
            "meta": {},
            "summary": {},
            "languages": {},
            "repo_summary": {},
            "security": {},
            "ai_code_review": {},
            "metrics": {},
        }

        logger.info("[orchestrator] Detecting languages")

        # 1) Detect languages
        try:
            langs = await self.agent.call_tool("detect_languages", {"path": repo_path})
            result["languages"]["detected"] = langs
        except Exception as e:
            logger.exception("[orchestrator] detect_languages failed")
            result["languages"]["error"] = str(e)

        logger.info("[orchestrator] Collecting repo summary")
        
        # 2) Repo summary (scope, file structure)
        repo_summary = None
        try:
            repo_summary = await self.agent.call_tool("collect_repo_summary", {"path": repo_path})
            result["repo_summary"] = repo_summary
        except Exception as e:
            logger.exception("[orchestrator] collect_repo_summary failed")
            result["repo_summary_error"] = str(e)

        logger.info("[orchestrator] Language-specific metrics")
        
        # 3) Language-specific metrics (line counts, later: linters, etc.)
        try:
            exts = result.get("languages", {}).get("detected", {}).get("extensions", [])
            lang_metrics = await self.language_agent.analyze_languages(repo_path, exts)
            result["metrics"]["languages"] = lang_metrics
        except Exception as e:
            result["metrics"]["languages_error"] = str(e)

        logger.info("[orchestrator] Static security scan")
        # 4) Basic static security (simple pattern scan, optional)
        try:
            sec = await self.agent.call_tool("basic_security_scan", {"path": repo_path})
            result["security"]["static_scan"] = sec
        except Exception as e:
            logger.exception("[orchestrator] basic_security_scan failed")
            result["security"]["static_scan_error"] = str(e)

        logger.info("[orchestrator] AI code review")
        # 5) AI code review (pro-level code review)
        try:
            review = await self.agent.call_tool(
                "ai_code_review",
                {"path": repo_path, "repo_summary": repo_summary, "focus": "general"},
            )
            result["ai_code_review"] = review
            logger.info("[orchestrator] AI code review done")
        except Exception as e:
            logger.exception("[orchestrator] ai_code_review failed")
            result["ai_code_review_error"] = str(e)

        # after ai_code_review
        try:
            review_data = result["ai_code_review"].get("review") or {}
            summary_scores = _compute_summary_from_review(review_data)
            result["summary"]["scores"] = summary_scores
        except Exception:
            result["summary"]["scores_error"] = str(e)

        logger.info("[orchestrator] AI summary")
        # 6) AI summary (optional high-level summary for UI)
        try:
            summary = await self.agent.call_tool("ai_summary", {"report": result})
            result["summary"] = summary
        except Exception:
            pass

        return result

def _compute_summary_from_review(review: dict) -> dict:
    """
    Derive high-level scores and counts from ai_code_review.
    Very simple heuristic; adjust as needed.
    """
    def count_issues(section_name: str):
        sec = review.get(section_name) or {}
        issues = sec.get("issues") or []
        return issues

    all_issues = []
    for section in ["code_quality", "performance", "security"]:
        all_issues.extend(count_issues(section))

    severity_weights = {"low": 1, "medium": 3, "high": 5, "critical": 8}
    total_weight = 0
    for issue in all_issues:
        sev = (issue.get("severity") or "low").lower()
        total_weight += severity_weights.get(sev, 1)

    # very rough scoring: fewer weighted issues → higher score
    base_score = max(0, 100 - min(total_weight, 100))

    # derive some category-specific scores (placeholder)
    sec_issues = count_issues("security")
    perf_issues = count_issues("performance")

    def score_from_issues(issues):
        w = 0
        for i in issues:
            sev = (i.get("severity") or "low").lower()
            w += severity_weights.get(sev, 1)
        return max(0, 100 - min(w * 2, 100))

    security_score = score_from_issues(sec_issues)
    perf_score = score_from_issues(perf_issues)

    # risk level from security_score
    if security_score > 80:
        risk = "low"
    elif security_score > 50:
        risk = "medium"
    else:
        risk = "high"

    return {
        "total_issues": len(all_issues),
        "overall_score": base_score,
        "security_score": security_score,
        "security_risk_level": risk,
        "performance_score": perf_score,
    }
