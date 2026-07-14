---
component: Service_18_Pipeline
tech_stack: PostgreSQL, Python/FastAPI
owner: Infrastructure Team
---

# Архитектура сервиса 18
Данный компонент отвечает за обработку потоков данных из ClickHouse.
Архитектура включает в себя кэширование в Redis и шардирование базы данных.
Оптимизировано для нагрузки до 1000 запросов в секунду.
