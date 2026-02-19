import ssl
from celery import Celery
from app.config import settings

celery = Celery("support_automation")

celery.conf.broker_url = settings.REDIS_URL
celery.conf.result_backend = settings.REDIS_URL
celery.conf.imports = ("app.tasks",)

celery.conf.broker_use_ssl = {"ssl_cert_reqs": ssl.CERT_REQUIRED}
celery.conf.redis_backend_use_ssl = {"ssl_cert_reqs": ssl.CERT_REQUIRED}

celery.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Kolkata",
    enable_utc=False,
    task_track_started=True,
    broker_connection_retry_on_startup=True,
    result_expires=3600,
)
