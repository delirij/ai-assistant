from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from bot.keyboards import get_main_keyboard

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.first_name}! Я BI-ассистент.\n\n"
        "Могу искать информацию по регламентам, отчетам и базе данных. "
        "Если нужно, могу также помочь сформулировать и выполнить запрос к данным.",
        reply_markup=get_main_keyboard()
    )


@router.message(F.text == "❓ Помощь")
@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "Что я умею:\n"
        "• искать информацию по регламентам и отчетам;\n"
        "• формулировать и выполнять SQL-запросы к базе данных;\n"
        "• помогать с вопросами по архитектуре и внутренним правилам.\n\n"
        "Можешь писать вопрос обычным текстом, например:\n"
        "«Кто владелец отчета Sales_Analysis?»\n"
        "«Проверь объем данных за последнюю неделю в таблице sales_data»",
        parse_mode="Markdown"
    )