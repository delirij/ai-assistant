import psycopg2
import os
from app.worker.celery_app import celery

def get_db_connection():
    # Используем настройки из .env, которые Docker прокидывает в окружение
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "db"),
        database=os.getenv("POSTGRES_DB", "ai_assistant_db"),
        user=os.getenv("POSTGRES_USER", "a.vink"),
        password=os.getenv("POSTGRES_PASSWORD", "supersecretpassword")
    )

@celery.task
def create_ticket_task(user_query: str):
    """Создает заявку в базе данных."""
    import uuid
    ticket_id = f"INC-{uuid.uuid4().hex[:6].upper()}"
    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO fact_msp_tickets (ticket_id, created_date, author_emp_id, category, priority, status) VALUES (%s, CURRENT_DATE, 1, 'General', 'Medium', 'New')",
                (ticket_id,)
            )
            conn.commit()
        return f"Заявка создана: {ticket_id}"
    except Exception as e:
        return f"Ошибка при сохранении заявки: {e}"
    finally:
        conn.close()