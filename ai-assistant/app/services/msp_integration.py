import uuid

def create_ticket(user_query: str) -> str:
    """Заглушка для интеграции с Jira / OTRS / ServiceDesk"""
    # В будущем здесь будет POST-запрос к API Service Desk
    ticket_id = f"INC-{uuid.uuid4().hex[:6].upper()}"
    return f"✅ Создана заявка **{ticket_id}** по вашему обращению: '{user_query}'. Специалисты техподдержки скоро свяжутся с вами."