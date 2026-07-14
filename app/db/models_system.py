import uuid
from datetime import datetime
from sqlalchemy import String, Text, DateTime, Float, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID

from app.db.database import Base

class ChatHistory(Base):
    """Таблица для хранения истории диалогов (Memory)"""
    __tablename__ = "chat_history"
    __table_args__ = {'schema': 'ai_system'}

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id: Mapped[str] = mapped_column(String(255), index=True, comment="ID чата в Telegram или вебе")
    role: Mapped[str] = mapped_column(String(50), comment="user или assistant")
    content: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

class QueryLog(Base):
    """Таблица аудита: кто какие SQL-запросы генерировал"""
    __tablename__ = "query_logs"
    __table_args__ = {'schema': 'ai_system'}

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[str] = mapped_column(String(255), index=True)
    question: Mapped[str] = mapped_column(Text, comment="Оригинальный вопрос пользователя")
    generated_sql: Mapped[str] = mapped_column(Text, nullable=True, comment="Сгенерированный LLM запрос")
    status: Mapped[str] = mapped_column(String(50), comment="success или error")
    execution_time_ms: Mapped[float] = mapped_column(Float, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())