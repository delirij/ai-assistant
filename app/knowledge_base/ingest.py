import os
import frontmatter
from datetime import date, datetime
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from app.core.config import get_settings

settings = get_settings()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCS_DIR = os.path.join(BASE_DIR, "docs")
DB_DIR = os.path.join(BASE_DIR, "db")


def load_with_metadata(file_path):
    """Читает Markdown-файл и нормализует метаданные для ChromaDB."""
    with open(file_path, "r", encoding="utf-8") as f:
        post = frontmatter.load(f)
        metadata = post.metadata

        cleaned_metadata = {}
        for key, value in metadata.items():
            if isinstance(value, (date, datetime)):
                cleaned_metadata[key] = value.isoformat()
            elif isinstance(value, (int, float, bool, str)) or value is None:
                cleaned_metadata[key] = value
            else:
                cleaned_metadata[key] = str(value)

        return Document(page_content=post.content, metadata=cleaned_metadata)


def build_vector_db():
    docs = []

    print(f"Сканирую документы в: {DOCS_DIR}")
    for root, _, files in os.walk(DOCS_DIR):
        for file in files:
            if file.endswith(".md"):
                file_path = os.path.join(root, file)
                print(f"Загружаю: {file}")
                docs.append(load_with_metadata(file_path))

    if not docs:
        print("Документы не найдены. Проверьте папку docs/.")
        return

    # Небольшой overlap помогает не терять смысл на стыках фрагментов.
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)
    print(f"Документы разбиты на {len(chunks)} фрагментов.")

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text",
        base_url=settings.OLLAMA_BASE_URL
    )

    print("Создаю векторную базу...")
    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_DIR
    )
    print(f"Индексация завершена. База сохранена в {DB_DIR}")


if __name__ == "__main__":
    build_vector_db()