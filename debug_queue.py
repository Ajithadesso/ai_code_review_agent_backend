# debug_queue.py
from app.services.jobs import analysis_queue

print("Queue name:", analysis_queue.name)
print("Queued jobs:", analysis_queue.count)
print("Job IDs:", [job.id for job in analysis_queue.jobs])
    