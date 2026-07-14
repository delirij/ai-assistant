import logging
from sqlalchemy import create_engine, text
from app.core.config import get_settings
from app.core.llm_config import get_llm

logger = logging.getLogger(__name__)
settings = get_settings()


def create_ticket(question: str) -> str:
    logger.info("Начинаю создание тикета по запросу: %s", question)

    try:
        llm = get_llm(temperature=0.0)
        prompt = f"""
        Ты — IT-диспетчер. Пользователь просит создать заявку/тикет.
        Извлеки из его текста саму суть проблемы в одно четкое и понятное предложение.
        Убери слова "создай тикет", "пожалуйста", "заявка" и т.д.

        Текст пользователя: "{question}"

        Верни строго только суть проблемы.
        """
        subject = llm.invoke(prompt).content.strip()
        logger.info("Суть тикета извлечена: %s", subject)

        engine = create_engine(settings.sync_database_url)
        with engine.connect() as conn:
            sql = text('''
                INSERT INTO fact_msp_tickets (author_id, subject, status)
                VALUES (:author_id, :subject, :status)
                RETURNING id;
            ''')
            result = conn.execute(sql, {
                "author_id": 1,
                "subject": subject,
                "status": "Открыт"
            })
            ticket_id = result.scalar()

            conn.commit()

        logger.info("Тикет #%s сохранен в базе.", ticket_id)

        return (
            f"Заявка зарегистрирована.\n\n"
            f"Номер тикета: #{ticket_id}\n"
            f"Описание: {subject}\n"
            f"Статус: Открыт\n\n"
            f"Мы сообщим, когда специалист возьмет ее в работу."
        )

    except Exception as e:
        logger.error("Ошибка при создании тикета: %s", e, exc_info=True)
        return "При сохранении заявки произошла техническая ошибка. Попробуйте позже."