from app.core.llm_config import get_llm
from app.services.sql_generator import generate_and_run_sql
from app.services.rag_service import answer_from_knowledge_base
from app.services.msp_integration import create_ticket

def dispatch_query(question: str) -> str:
    """Классифицирует намерение пользователя (Intent Router)"""
    llm = get_llm(temperature=0.0)
    
    prompt = f"""
    Классифицируй запрос пользователя в одну из трех категорий:
    1. SQL - если вопрос касается статистики, сумм, фильтрации данных, отчетов по ЭДО, дат или витрин.
    2. RAG - если вопрос касается регламентов, документации, инструкций или FAQ.
    3. TICKET - если пользователь жалуется на ошибку, отсутствие данных, или прямо просит создать заявку/тикет.
    
    Запрос: "{question}"
    
    Верни строго ОДНО слово: SQL, RAG или TICKET. Больше ничего не пиши.
    """
    
    response = llm.invoke(prompt)
    intent = response.content.strip().upper()
    
    # Маршрутизируем запрос
    if "SQL" in intent:
        return generate_and_run_sql(question)
    elif "TICKET" in intent:
        return create_ticket(question)
    else:
        # RAG выступает как фоллбэк (по умолчанию)
        return answer_from_knowledge_base(question)