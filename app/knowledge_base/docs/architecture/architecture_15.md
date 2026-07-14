---
component: Service_15_Pipeline
tech_stack: PostgreSQL, Kafka
owner: Infrastructure Team
---

# Архитектура сервиса 15
Данный компонент отвечает за обработку потоков данных из Superset.
Архитектура включает в себя кэширование в Redis и шардирование базы данных.
Оптимизировано для нагрузки до 1000 запросов в секунду.
