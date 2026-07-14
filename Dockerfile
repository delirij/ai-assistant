FROM python:3.11-slim

# Настройка окружения для максимальной скорости и стабильности
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHON_KEYRING_BACKEND=keyring.backends.null.Keyring \
    POETRY_VIRTUALENVS_CREATE=false

# Рабочая директория внутри контейнера
WORKDIR /app

# Системные зависимости для сборки C-расширений (библиотеки PostgreSQL и компилятор)
RUN apt-get update && \
    apt-get install -y --no-install-recommends gcc libpq-dev python3-dev && \
    rm -rf /var/lib/apt/lists/*

# Безопасная установка менеджера зависимостей
RUN pip install --no-cache-dir "poetry>=2.0.0"

# Копируем конфигурацию пакетов
COPY pyproject.toml poetry.lock ./

# Классический запуск без использования синтаксиса BuildKit
RUN poetry config installer.max-workers 4 && \
    poetry install --only main --no-root --no-interaction --no-ansi


# Копируем весь исходный код
COPY . .
