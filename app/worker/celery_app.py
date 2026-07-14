from celery import Celery
import os

# Получаем адрес Redis из переменных окружения
redis_url = os.getenv("REDIS_URL", "redis://redis:6380/0")

# Создаем объект celery
celery = Celery(
    "worker",
    broker=redis_url,
    backend=redis_url,
    include=["app.worker.tasks"] 
)

celery.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Europe/Moscow",
    enable_utc=True,
)