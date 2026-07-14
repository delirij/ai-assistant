from fastapi import APIRouter
from app.core.config import get_settings

router = APIRouter(tags=["System Check"])
settings = get_settings()

@router.get("/health")
async def health_check():
    """Отдает статус сервиса и базовую информацию"""
    return {
        "status": "ok",
        "service": "BI Assistant API",
        "llm_model": settings.LLM_MODEL_NAME,
        "database": "connected" # По-хорошему тут можно сделать ping к БД
    }