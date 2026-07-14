import asyncio
import logging
from aiogram import Router, F
from aiogram.types import Message
from app.services.agent_dispatcher import dispatch_query

router = Router()
logger = logging.getLogger(__name__)


@router.message(F.text)
async def process_ai_query(message: Message):
    if message.text == "❓ Помощь":
        return

    await message.bot.send_chat_action(chat_id=message.chat.id, action="typing")
    logger.info("Запрос от %s: %s", message.from_user.id, message.text)

    try:
        # Синхронная часть может быть долгой, поэтому выносим ее в отдельный поток.
        response = await asyncio.to_thread(dispatch_query, message.text, str(message.from_user.id))

        await message.answer(response)

    except Exception as e:
        logger.error("Ошибка генерации ответа: %s", e, exc_info=True)
        await message.answer(
            "Сервис временно не отвечает. Попробуйте переформулировать запрос."
        )