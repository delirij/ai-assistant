import logging

from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine

from app.core.config import get_settings

logger = logging.getLogger(__name__)

settings = get_settings()

class Base(AsyncAttrs, DeclarativeBase):
    pass

engine = create_async_engine(
    url=settings.database_url,
    echo=True,
)

async_session_maker = async_sessionmaker(bind=engine,expire_on_commit=False)

