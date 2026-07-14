from langchain_community.vectorstores.pgvector import PGVector
from langchain_community.embeddings import HuggingFaceEmbeddings
from app.core.config import get_settings

settings = get_settings()

# Загружаем легковесную open-source модель для создания эмбеддингов локально
# При первом запуске она скачается (около 80 МБ)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def get_vector_store() -> PGVector:
    """
    Инициализирует подключение к векторной таблице корпоративной базы знаний.
    Обрати внимание: LangChain использует синхронный драйвер psycopg2 под капотом.
    """
    store = PGVector(
        connection_string=settings.sync_database_url,
        embedding_function=embeddings,
        collection_name="corporate_knowledge_base",
        use_jsonb=True
    )
    return store