from app.worker.celery_app import celery

@celery.task
def test_connection():
    return "Связь с воркером установлена!"