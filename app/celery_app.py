import os
from celery import Celery

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "distributed_job_queue",
    broker=REDIS_URL,
    backend=REDIS_URL
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    task_track_started=True,
    worker_prefetch_multiplier=1
)

celery_app.conf.task_routes = {
    "app.tasks.process_data_high": {"queue": "high_priority"},
    "app.tasks.process_data": {"queue": "default"},
    "app.tasks.process_data_low": {"queue": "low_priority"},
}

celery_app.conf.task_track_started = True
celery_app.autodiscover_tasks(["app"])