import re
import logging
from langchain_community.utilities.sql_database import SQLDatabase
from app.core.config import get_settings
from app.core.llm_config import get_llm

logger = logging.getLogger(__name__)
settings = get_settings()


def extract_sql(text: str) -> str:
    """Извлекает SQL из ответа модели."""
    tick = "```"
    match = re.search(rf'{tick}sql\s*(.*?)\s*{tick}', text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()

    match = re.search(rf'{tick}(.*?){tick}', text, re.DOTALL)
    if match:
        return match.group(1).strip()

    match = re.search(r'(SELECT.*?;?)', text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()

    return text.strip()


def validate_sql(sql_query: str) -> bool:
    """Проверяем, что запрос не меняет данные."""
    forbidden = ['DROP', 'DELETE', 'UPDATE', 'INSERT', 'ALTER', 'TRUNCATE', 'GRANT']
    return not any(re.search(rf'\b{word}\b', sql_query.upper()) for word in forbidden)


def generate_and_run_sql(question: str) -> str:
    db = SQLDatabase.from_uri(
        settings.sync_database_url,
        engine_args={"connect_args": {"options": "-csearch_path=public,uat_ods"}},
        include_tables=[
            "fact_msp_tickets", "fact_edo_documents", "fact_sales",
            "fact_reports_catalog", "dim_employees", "dim_departments"
        ]
    )
    llm = get_llm(temperature=0.0)

    db_schema = db.get_table_info()

    tick = "```"
    prompt = f"""Ты — эксперт по PostgreSQL. Переведи вопрос пользователя в SQL-запрос.

СЛОВАРЬ ТАБЛИЦ И КОЛОНОК:
- сотрудники, работники -> dim_employees
- отдел, департамент -> dim_departments
- тикеты, заявки -> fact_msp_tickets
- содержание, тема, текст заявки, о чем заявка -> колонка subject (в fact_msp_tickets)
- отчеты -> fact_reports_catalog
- создатель, автор, кто создал -> ОБЯЗАТЕЛЬНО делай JOIN с dim_employees и выводи колонку full_name (НИКОГДА не возвращай просто цифру author_id или owner_id!).

СТРУКТУРА БАЗЫ:
{db_schema}

ПРАВИЛА НАПИСАНИЯ SQL:
1. ЕСЛИ ВОПРОС СОСТАВНОЙ (например, "сколько отчетов" И "выведи список"), используй подзапрос в SELECT для подсчета по конкретному человеку. Не ставь глобальный WHERE на весь запрос.
2. ПРАВИЛО "ПОСЛЕДНЕГО": если пользователь просит найти "последнюю" или "самую свежую" запись, ОБЯЗАТЕЛЬНО используй сортировку (ORDER BY id DESC или ORDER BY created_at DESC) перед LIMIT 1. Иначе база отдаст самую старую запись.
3. Выбирай текстовые колонки (subject, full_name), если просят показать содержание, имена или названия. Не возвращай только ID.

ЗАДАЧА: Напиши SQL-запрос для: "{question}"
Если вопрос вообще не относится к этим данным, верни слово: ОТКАЗ.

ОТВЕТ СТРОГО В ФОРМАТЕ:
{tick}sql
SELECT ...
{tick}
"""

    raw_response = llm.invoke(prompt).content.strip()

    if "ОТКАЗ" in raw_response.upper():
        return "В корпоративной базе данных нет информации по этому запросу."

    current_sql = extract_sql(raw_response)

    if not current_sql.upper().startswith("SELECT"):
        return "Не удалось понять, как получить эти данные из базы."

    max_retries = 3

    for attempt in range(max_retries):
        if not validate_sql(current_sql):
            return "Запрос отклонен политикой безопасности."

        logger.info("Пытаюсь выполнить SQL. Попытка %s/%s: %s", attempt + 1, max_retries, current_sql)

        try:
            result = db.run(current_sql)
            logger.info("Результат из базы: %s", result)

            if not result or result == "[]" or result == "None":
                return "По этому запросу данных не нашлось."

            answer_prompt = f"Вопрос: {question}. Результат SQL: {result}. Ответь кратко и понятно для пользователя. Отвечай строго на русском языке."
            return llm.invoke(answer_prompt).content

        except Exception as e:
            error_msg = str(e)
            logger.warning("Ошибка базы данных: %s", error_msg)

            if attempt == max_retries - 1:
                logger.error("Все попытки исправить SQL исчерпаны.")
                return "При анализе данных возникла сложная ошибка. Попробуйте сформулировать вопрос проще."

            logger.info("Прошу модель поправить запрос.")

            fix_prompt = f"""
            Ты написал SQL запрос:
            {current_sql}

            Возникла ошибка PostgreSQL:
            {error_msg}

            СТРУКТУРА ТАБЛИЦ:
            {db_schema}

            Исправь запрос так, чтобы он работал.
            ПРАВИЛО: проверь, что JOIN сделан правильно, использованы текстовые колонки и добавлен ORDER BY DESC для поиска последних записей.
            Верни только исправленный SQL код в формате:
            {tick}sql
            SELECT ...
            {tick}
            """
            fix_response = llm.invoke(fix_prompt).content.strip()
            current_sql = extract_sql(fix_response)

    return "Произошла непредвиденная ошибка в генераторе SQL."