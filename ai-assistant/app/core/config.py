from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # БД
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int
    
    # Redis
    REDIS_HOST: str
    REDIS_PORT: int
    
    # Интеграции
    BOT_TOKEN: str
    OLLAMA_BASE_URL: str
    LLM_MODEL_NAME: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    @computed_field
    @property
    def database_url(self) -> str:
        """Формирует строку подключения к базе для asyncpg (основное приложение)"""
        return (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )
        
    @computed_field
    @property
    def sync_database_url(self) -> str:
        """Синхронное подключение (нужно для LangChain SQL Agent)"""
        return (
            f"postgresql+psycopg2://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

    @computed_field
    @property
    def redis_url(self) -> str:
        """Строка подключения к Redis для Celery"""
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}/0"

def get_settings() -> Settings:
    """Фабрика для получения экземпляра Settings"""
    return Settings()