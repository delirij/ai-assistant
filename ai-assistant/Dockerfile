# Используем легковесный образ Python
FROM python:3.11-slim

# Рабочая директория внутри контейнера
WORKDIR /app

# Устанавливаем системные зависимости, необходимые для компиляции psycopg2 и pgvector
RUN apt-get update && \
    apt-get install -y gcc libpq-dev && \
    rm -rf /var/lib/apt/lists/*

# Устанавливаем Poetry
RUN pip install poetry

# Копируем ТОЛЬКО pyproject.toml (без poetry.lock, чтобы избежать конфликтов)
COPY pyproject.toml ./

# Настраиваем Poetry, генерируем свежий lock-файл внутри контейнера и устанавливаем зависимости
RUN poetry config virtualenvs.create false && \
    poetry lock && \
    poetry install --no-root

# Копируем весь остальной код проекта
COPY . .