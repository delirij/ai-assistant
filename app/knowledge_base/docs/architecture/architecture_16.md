---
component: Service_16_Pipeline
tech_stack: Apache Airflow, PostgreSQL
owner: Infrastructure Team
---

# Архитектура сервиса 16
Данный компонент отвечает за обработку потоков данных из Superset.
Архитектура включает в себя кэширование в Redis и шардирование базы данных.
Оптимизировано для нагрузки до 1000 запросов в секунду.
