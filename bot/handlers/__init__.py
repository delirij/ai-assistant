from aiogram import Router
from .base import router as base_router
from .assistant import router as assistant_router

main_router = Router()

# Порядок важен: сначала базовые команды, потом перехватчик текста ИИ
main_router.include_router(base_router)
main_router.include_router(assistant_router)