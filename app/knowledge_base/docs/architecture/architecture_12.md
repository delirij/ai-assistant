---
component: Service_12_Pipeline
tech_stack: Apache Airflow, Kafka
owner: Infrastructure Team
---

# Архитектура сервиса 12
Данный компонент отвечает за обработку потоков данных из Custom.
Архитектура включает в себя кэширование в Redis и шардирование базы данных.
Оптимизировано для нагрузки до 1000 запросов в секунду.
