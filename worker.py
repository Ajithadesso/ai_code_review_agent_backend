import os
import sys
from redis import Redis
from rq import Worker, Queue
from dotenv import load_dotenv

# Ensure app package is on path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.config import settings
from app.plugins.loader import load_plugins
from app.registry import list_tools

load_dotenv()

# Load plugins (register tools) before worker starts
load_plugins()
print(f"[worker] TOOLS LOADED: {list_tools()}")

redis_conn = Redis.from_url(settings.REDIS_URL)
queues = ["analysis"]

if __name__ == "__main__":
    worker = Worker([Queue(name, connection=redis_conn) for name in queues])
    print("WORKER REDIS_URL:", settings.REDIS_URL)
    print("[worker] Starting worker, listening on:", queues)
    worker.work()
