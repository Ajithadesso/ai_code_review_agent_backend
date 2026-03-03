from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
import os

from app.plugins.loader import load_plugins
from app.services.repos import clone_repo, cleanup_repo
from app.services.jobs import enqueue_job, get_job_status
from app.jobs.analysis_job import run_analysis_job
from app.services.storage import Storage
from app.mcp_server import mcp_app

app = FastAPI(title="AI Code Analyzer API")

# CORS for frontend dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount MCP-style tool endpoint at /mcp
app.mount("/mcp", mcp_app)

# Load tools
load_plugins()
storage = Storage()

@app.post("/analyze")
def analyze(repo_path: str = Query(..., description="Git URL or local path")):
    """
    Start analysis job.
    If repo_path starts with http, it will be cloned into tmp_repos.
    """
    if repo_path.startswith("http"):
        try:
            clone_path = clone_repo(repo_path)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Failed to clone repo: {e}")
    else:
        clone_path = repo_path
        if not os.path.exists(clone_path):
            raise HTTPException(status_code=400, detail="Local path does not exist")

    # derive repo name from URL or path
    repo_name = os.path.basename(repo_path.rstrip("/").replace(".git", "")) or "repo"

    job_id = enqueue_job(run_analysis_job, clone_path, repo_name)
    return {"job_id": job_id, "repo_name": repo_name}

@app.get("/status/{job_id}")
def status(job_id: str):
    """
    Get job status and (when finished) the result.
    """
    return get_job_status(job_id)

@app.get("/report/{repo_name}")
def get_report(repo_name: str):
    """
    Fetch a saved report by repo name.
    """
    report = storage.get_report(repo_name)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return report

@app.delete("/temp/{job_id}")
def delete_temp(job_id: str):
    """
    Explicit cleanup endpoint: user clicks 'delete' after analysis.
    Uses stored repo_path from job result.
    """
    job_info = get_job_status(job_id)
    if job_info["status"] == "not_found":
        raise HTTPException(status_code=404, detail="Job not found")

    result = job_info.get("result")
    if not result or "repo_path" not in result:
        raise HTTPException(status_code=400, detail="No repo_path stored for this job")

    cleanup_repo(result["repo_path"])
    return {"status": "deleted", "path": result["repo_path"]}


# main.py
# from fastapi import FastAPI, HTTPException, Query
# from fastapi.middleware.cors import CORSMiddleware
# import os

# from app.plugins.loader import load_plugins
# from app.services.repos import clone_repo, cleanup_repo
# from app.jobs.analysis_job import run_analysis_job
# from app.services.storage import Storage
# from app.mcp_server import mcp_app

# app = FastAPI(title="AI Code Analyzer API")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # tighten in prod
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# app.mount("/mcp", mcp_app)

# load_plugins()
# storage = Storage()

# @app.post("/analyze")
# def analyze(repo_path: str = Query(..., description="Git URL or local path")):
#     """
#     Run analysis synchronously and return the report directly.
#     """
#     if repo_path.startswith("http"):
#         try:
#             clone_path = clone_repo(repo_path)
#         except Exception as e:
#             raise HTTPException(status_code=400, detail=f"Failed to clone repo: {e}")
#     else:
#         clone_path = repo_path
#         if not os.path.exists(clone_path):
#             raise HTTPException(status_code=400, detail="Local path does not exist")

#     repo_name = os.path.basename(repo_path.rstrip("/").replace(".git", "")) or "repo"

#     # run sync (no Redis, no RQ)
#     result = run_analysis_job(clone_path, repo_name)
#     # result is {"report": ..., "repo_path": ...}
#     return {"job_id": "sync", "repo_name": repo_name, "result": result}

# @app.get("/status/{job_id}")
# def status(job_id: str):
#     # not used in sync mode
#     return {"status": "not_supported", "result": None}

# @app.get("/report/{repo_name}")
# def get_report(repo_name: str):
#     report = storage.get_report(repo_name)
#     if not report:
#         raise HTTPException(status_code=404, detail="Report not found")
#     return report

# @app.delete("/temp/{job_id}")
# def delete_temp(job_id: str):
#     raise HTTPException(status_code=400, detail="Delete temp not supported in sync mode")

