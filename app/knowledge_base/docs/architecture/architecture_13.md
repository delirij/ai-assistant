---
component: Service_13_Pipeline
tech_stack: PostgreSQL, Python/FastAPI
owner: Infrastructure Team
---

# Архитектура сервиса 13
Данный компонент отвечает за обработку потоков данных из ClickHouse.
Архитектура включает в себя кэширование в Redis и шардирование базы данных.
Оптимизировано для нагрузки до 1000 запросов в секунду.
