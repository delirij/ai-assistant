import redis
import logging
from app.core.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()

try:
    redis_client = redis.Redis(
        host=settings.REDIS_HOST,
        port=settings.REDIS_PORT,
        decode_responses=True
    )
except Exception as e:
    logger.error("Не удалось подключиться к Redis: %s", e)
    redis_client = None


def get_chat_history(user_id: str, limit: int = 4) -> str:
    """Возвращает последние сообщения диалога."""
    if not redis_client:
        return ""

    key = f"chat_history:{user_id}"
    history = redis_client.lrange(key, 0, limit - 1)

    return "\n".join(reversed(history)) if history else ""


def add_to_history(user_id: str, role: str, content: str):
    """Сохраняет реплику в память диалога."""
    if not redis_client:
        return

    key = f"chat_history:{user_id}"

    short_content = content if len(content) < 500 else content[:500] + "..."
    msg = f"{role}: {short_content}"

    redis_client.lpush(key, msg)
    redis_client.ltrim(key, 0, 9)
    redis_client.expire(key, 3600)