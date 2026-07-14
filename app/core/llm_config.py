from langchain_ollama import ChatOllama
from app.core.config import get_settings

settings = get_settings()


def get_llm(temperature: float = 0.0) -> ChatOllama:
    """Создает клиент для LLM с нужной температурой."""
    return ChatOllama(
        base_url=settings.OLLAMA_BASE_URL,
        model=settings.LLM_MODEL_NAME,
        temperature=temperature
    )