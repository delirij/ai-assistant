import logging
from fastapi import APIRouter, Request, BackgroundTasks

router = APIRouter(tags=["External Webhooks"])
logger = logging.getLogger(__name__)


@router.post("/ticket-update")
async def ticket_webhook(request: Request, background_tasks: BackgroundTasks):
    payload = await request.json()
    logger.info("Получен вебхук от трекера: %s", payload)

    return {"status": "accepted", "message": "Webhook processed"}