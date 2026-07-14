---
component: Service_9_Pipeline
tech_stack: PostgreSQL, Apache Airflow
owner: Infrastructure Team
---

# Архитектура сервиса 9
Данный компонент отвечает за обработку потоков данных из PowerBI.
Архитектура включает в себя кэширование в Redis и шардирование базы данных.
Оптимизировано для нагрузки до 1000 запросов в секунду.
