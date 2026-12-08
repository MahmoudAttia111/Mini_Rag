from celery import Celery
from helpers.config import get_settings

settings = get_settings()

celery_app = Celery(
    "minirag",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    include=["tasks.file_processing"],
)

celery_app.conf.update(
    task_serializer=settings.CELERY_TASK_SERIALIZER,
    result_serializer=settings.CELERY_TASK_SERIALIZER,
    accept_content=[settings.CELERY_TASK_SERIALIZER],
    task_acks_late=settings.CELERY_TASK_ACKS_LATE,
    task_time_limit=settings.CELERY_TASK_TIME_LIMIT,
    worker_concurrency=settings.CELERY_WORKER_CONCURRENCY,
    task_ignore_result=False,
    result_expires=3600,
    task_default_queue="default",
    task_default_retry_delay=60,
    broker_connection_retry_on_startup=True,
    task_routes={
        "tasks.file_processing.process_project_files": {"queue": "file_processing"},
    },
)