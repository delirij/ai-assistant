import logging
from app.core.llm_config import get_llm
from app.services.sql_generator import generate_and_run_sql
from app.services.rag_service import ask_knowledge_base
from app.services.msp_integration import create_ticket
from app.core.memory import get_chat_history, add_to_history

logger = logging.getLogger(__name__)


def dispatch_query(question: str, user_id: str = "default_user") -> str:
    try:
        llm = get_llm(temperature=0.0)
        history = get_chat_history(user_id)

        add_to_history(user_id, "User", question)

        prompt = f"""Ты — диспетчер запросов. У тебя две задачи:
1. Определить категорию запроса.
2. Восстановить контекст из истории (если в вопросе есть местоимения: он, она, его).

История диалога:
{history if history else "Пусто"}

Текущий запрос: "{question}"

КАТЕГОРИИ:
- SQL: поиск данных, статистика, работники, отчеты, сколько заявок.
- TICKET: просьба создать/завести новую заявку на техподдержку.
- RAG: вопросы по инструкциям и правилам.

ОТВЕТЬ СТРОГО В ТАКОМ ФОРМАТЕ (две строки):
КАТЕГОРИЯ: [SQL, RAG или TICKET]
ВОПРОС: [Переписанный запрос с именами вместо местоимений, либо оригинальный запрос. НЕ ОТВЕЧАЙ НА НЕГО!]
"""

        response = llm.invoke(prompt).content.strip()
        logger.info("Ответ диспетчера:\n%s", response)

        raw_intent = "RAG"
        actual_question = question

        for line in response.split('\n'):
            line = line.strip()
            if line.startswith("КАТЕГОРИЯ:"):
                raw_intent = line.replace("КАТЕГОРИЯ:", "").strip().upper()
            elif line.startswith("ВОПРОС:"):
                actual_question = line.replace("ВОПРОС:", "").strip()

        logger.info("Интент: %s | Вопрос для обработчика: '%s'", raw_intent, actual_question)

        # Если маршрут не распознан, используем базу знаний как запасной вариант.
        if "SQL" in raw_intent:
            answer = generate_and_run_sql(actual_question)
        elif "TICKET" in raw_intent:
            answer = create_ticket(actual_question)
        else:
            answer = ask_knowledge_base(actual_question)

        add_to_history(user_id, "Bot", answer)

        return answer

    except Exception as e:
        logger.error("Ошибка в диспетчере: %s", e, exc_info=True)
        return "Не удалось выбрать обработчик запроса. Обратитесь к администратору."