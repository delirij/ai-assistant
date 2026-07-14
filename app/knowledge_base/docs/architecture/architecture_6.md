---
component: Service_6_Pipeline
tech_stack: Kafka, PostgreSQL
owner: Infrastructure Team
---

# Архитектура сервиса 6
Данный компонент отвечает за обработку потоков данных из Superset.
Архитектура включает в себя кэширование в Redis и шардирование базы данных.
Оптимизировано для нагрузки до 1000 запросов в секунду.
