from fastapi import Header, HTTPException
from app.core.config import get_settings

settings = get_settings()

async def verify_api_key(x_api_key: str = Header(..., description="Секретный ключ для доступа к API")):
    """
    Dependency для проверки API-ключа.
    Добавь переменную API_KEY в свой файл .env!
    """
    # Если в конфиге пока нет API_KEY, используем временный
    expected_key = getattr(settings, "API_KEY", "dev_super_secret_key")
    
    if x_api_key != expected_key:
        raise HTTPException(status_code=403, detail="Доступ запрещен. Неверный API ключ.")
    
    return x_api_key