import redis
from rq import Queue
from rq.job import Job
from app.config import settings

redis_conn = redis.Redis.from_url(settings.REDIS_URL)
analysis_queue = Queue("analysis", connection=redis_conn)

def enqueue_job(func, *args, **kwargs) -> str:
    job = analysis_queue.enqueue(func, *args, **kwargs)
    print("[enqueue_job] Enqueued", job.id, "func=", func)
    return job.id

def get_job(job_id: str) -> Job | None:
    try:
        return Job.fetch(job_id, connection=redis_conn)
    except Exception:
        return None

def get_job_status(job_id: str):
    job = get_job(job_id)
    if not job:
        return {"status": "not_found"}

    return {
        "status": job.get_status(),
        "result": job.result,
    }
