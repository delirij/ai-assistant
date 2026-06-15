import re
import logging
from langchain_community.utilities.sql_database import SQLDatabase
from app.core.config import get_settings
from app.core.llm_config import get_llm
from app.mrp.context_builder import build_mrp_context

logger = logging.getLogger(__name__)
settings = get_settings()

def validate_sql(sql_query: str) -> bool:
    """Песочница: запрещаем любые модификации базы данных"""
    forbidden_keywords = ['DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 'TRUNCATE', 'GRANT']
    upper_sql = sql_query.upper()
    for word in forbidden_keywords:
        if re.search(rf'\b{word}\b', upper_sql):
            return False
    return True

def generate_and_run_sql(question: str) -> str:
    """Создает SQL, выполняет его и формирует понятный ответ"""
    # Подключаемся к базе синхронно через psycopg2 (требование LangChain)
    db = SQLDatabase.from_uri(settings.sync_database_url, schema="uat_ods")
    llm = get_llm(temperature=0.0)
    mrp_context = build_mrp_context()
    
    # Шаг 1: Заставляем LLM написать только код
    sql_prompt = f"""Ты — Senior Data Analyst.
    Структура базы данных и бизнес-контекст:
    {mrp_context}
    
    Напиши PostgreSQL запрос для ответа на вопрос пользователя: "{question}"
    Верни ТОЛЬКО SQL-код. Без markdown-тегов (```sql), без объяснений.
    """
    
    response = llm.invoke(sql_prompt)
    sql_query = response.content.replace("```sql", "").replace("```", "").strip()
    logger.info(f"Сгенерированный SQL: {sql_query}")
    
    if not validate_sql(sql_query):
        return "❌ В целях безопасности этот запрос отклонен (обнаружены запрещенные команды)."
        
    # Шаг 2: Выполняем SQL в базе
    try:
        db_result = db.run(sql_query)
    except Exception as e:
        logger.error(f"Ошибка БД: {e}")
        return f"К сожалению, возникла ошибка при выполнении запроса в базе данных. Попробуй переформулировать."
        
    # Шаг 3: Переводим результат с машинного языка на человеческий
    answer_prompt = f"""
    Вопрос: {question}
    SQL-запрос: {sql_query}
    Ответ от базы данных: {db_result}
    
    Сформируй краткий бизнес-ответ для пользователя на основе этих данных. Не показывай сам SQL-код в ответе, просто дай результат.
    """
    final_answer = llm.invoke(answer_prompt)
    return final_answer.content