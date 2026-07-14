from fastapi import APIRouter
from .chat import router as chat_router
from .system import router as system_router
from .webhooks import router as webhooks_router

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(system_router, prefix="/system")
api_router.include_router(chat_router, prefix="/chat")
api_router.include_router(webhooks_router, prefix="/webhooks")