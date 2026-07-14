---
component: Service_4_Pipeline
tech_stack: Kafka, PostgreSQL
owner: Infrastructure Team
---

# Архитектура сервиса 4
Данный компонент отвечает за обработку потоков данных из ClickHouse.
Архитектура включает в себя кэширование в Redis и шардирование базы данных.
Оптимизировано для нагрузки до 1000 запросов в секунду.
