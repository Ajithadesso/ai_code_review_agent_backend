import asyncio
import logging
from app.agents.orchestrator import OrchestratorAgent
from app.services.storage import Storage

logger = logging.getLogger(__name__)

def run_analysis_job(repo_path: str, repo_name: str):
    """
    Entry point for RQ worker (sync).
    Inside we run the async orchestrator using asyncio.run.
    """
    logger.info(f"[job] Starting analysis for {repo_name} at {repo_path}")
    orchestrator = OrchestratorAgent()
    storage = Storage()

    async def _run():
        return await orchestrator.analyze_repo(repo_path)

    try:
        report = asyncio.run(_run())
        logger.info(f"[job] Finished orchestrator for {repo_name}")
    except Exception as e:
        logger.exception(f"[job] Orchestrator crashed for {repo_name}: {e}")
        raise

    storage.save_report(repo_name, report)
    logger.info(f"[job] Saved report for {repo_name}")

    return {"report": report, "repo_path": repo_path}
