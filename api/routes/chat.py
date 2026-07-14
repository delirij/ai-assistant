import asyncio
import logging
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from api.dependencies import verify_api_key
from app.services.agent_dispatcher import dispatch_query

router = APIRouter(tags=["AI Chat"])
logger = logging.getLogger(__name__)


class ChatRequest(BaseModel):
    question: str = Field(..., description="Вопрос пользователя к BI-ассистенту")
    user_id: str | None = Field(default="api_user", description="ID пользователя для логов")


class ChatResponse(BaseModel):
    answer: str = Field(..., description="Ответ от RAG или SQL агента")


@router.post("/ask", response_model=ChatResponse, dependencies=[Depends(verify_api_key)])
async def ask_assistant(request: ChatRequest):
    logger.info("API запрос от %s: %s", request.user_id, request.question)

    try:
        response_text = await asyncio.to_thread(dispatch_query, request.question)
        return ChatResponse(answer=response_text)

    except Exception as e:
        logger.error("Ошибка генерации ответа в API: %s", e, exc_info=True)
        raise HTTPException(status_code=500, detail="Внутренняя ошибка сервиса")