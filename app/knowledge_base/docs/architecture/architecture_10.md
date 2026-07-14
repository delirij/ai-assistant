---
component: Service_10_Pipeline
tech_stack: PostgreSQL, PostgreSQL
owner: Infrastructure Team
---

# Архитектура сервиса 10
Данный компонент отвечает за обработку потоков данных из ClickHouse.
Архитектура включает в себя кэширование в Redis и шардирование базы данных.
Оптимизировано для нагрузки до 1000 запросов в секунду.
