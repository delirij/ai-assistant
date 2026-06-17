-- Включаем расширение для работы с векторами (эмбеддингами)
CREATE EXTENSION IF NOT EXISTS vector;

-- Создаем отдельную схему для системных таблиц ассистента (чтобы не мешать uat_ods)
CREATE SCHEMA IF NOT EXISTS ai_system;