import logging
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from app.core.llm_config import get_llm
from app.core.config import get_settings

settings = get_settings()
logger = logging.getLogger(__name__)

_embeddings_cache = None
_db_cache = None


def get_vector_db():
    global _embeddings_cache, _db_cache
    if _db_cache is None:
        logger.info("Подключаем векторную базу и модели эмбеддингов...")

        _embeddings_cache = OllamaEmbeddings(
            model="nomic-embed-text",
            base_url=settings.OLLAMA_BASE_URL
        )

        _db_cache = Chroma(
            persist_directory="app/knowledge_base/db",
            embedding_function=_embeddings_cache
        )
        logger.info("Векторная база готова.")
    return _db_cache


def ask_knowledge_base(question: str) -> str:
    try:
        db = get_vector_db()

        docs = db.similarity_search(question, k=4)

        if not docs:
            return "В базе знаний нет подходящих регламентов или отчетов по этому запросу."

        context_chunks = []
        # Собираем несколько релевантных фрагментов в один контекст.
        for i, doc in enumerate(docs, 1):
            meta_str = "\n".join([f"- {key}: {value}" for key, value in doc.metadata.items() if value])
            chunk = f"=== ДОКУМЕНТ {i} ===\n{meta_str}\n{doc.page_content}"
            context_chunks.append(chunk)

        context = "\n\n".join(context_chunks)

        llm = get_llm(temperature=0.0)

        prompt = f"""Используй только текст ниже для ответа. Отвечай кратко и по делу, в 1-3 предложения.
Отвечай строго на русском языке. Если ответа нет, скажи: "Информация не найдена".

Контекст:
{context}

Вопрос: {question}
Ответ:"""

        logger.info(
            "Ищу ответ по базе знаний. Передано %s фрагментов контекста.",
            len(docs),
        )

        return llm.invoke(prompt).content.strip()

    except Exception as e:
        logger.error("Ошибка в RAG: %s", e, exc_info=True)
        return "При обращении к базе знаний произошла системная ошибка."