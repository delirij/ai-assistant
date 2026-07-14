-- 1. Схема для аналитики
CREATE SCHEMA IF NOT EXISTS uat_ods;

-- 2. Таблицы для статистики (исправлены под имена твоих файлов)
CREATE TABLE IF NOT EXISTS uat_ods.stat_edo_out_2023 (
    "period" date NULL,
    branch_key uuid NULL,
    src_id int2 NULL,
    segment_key uuid NULL,
    delivery_type_key uuid NULL,
    clnt_key uuid NULL,
    acc_num varchar NULL,
    chrg_sum numeric NULL,
    chrg_adj_sum numeric NULL,
    frc_code varchar NULL,
    is_new_acc bool NULL,
    ctr_num varchar NULL
);

CREATE TABLE IF NOT EXISTS uat_ods.stat_edo_out_2023_202512161021 (LIKE uat_ods.stat_edo_out_2023 INCLUDING ALL);

CREATE TABLE IF NOT EXISTS uat_ods.stat_edo_out_2024 (LIKE uat_ods.stat_edo_out_2023 INCLUDING ALL);

CREATE TABLE IF NOT EXISTS uat_ods.stat_edo_out_2024_202512161024 (LIKE uat_ods.stat_edo_out_2023 INCLUDING ALL);

CREATE TABLE IF NOT EXISTS uat_ods.stat_edo_out_b2c_group_202512161002 (
    "period" date NULL,
    branch_key uuid NULL,
    src_id int2 NULL,
    segment_key uuid NULL,
    delivery_type_key uuid NULL,
    countrows int4 NULL
);

CREATE TABLE IF NOT EXISTS uat_ods."stat_edo_out_DIM_EDO_DLV_TP" (
    dlv_tp_etln_key uuid NULL,
    dlv_tp_etln_nm varchar NULL,
    edo_dlv_tp_etln_nm varchar NULL
);

CREATE TABLE IF NOT EXISTS uat_ods.stat_edo_out_dim_brn (
    brn_key uuid NOT NULL PRIMARY KEY,
    brn_code varchar NULL,
    mrf_brn_code int2 NULL
);

CREATE TABLE IF NOT EXISTS uat_ods.stat_edo_out_dim_src (
    src_key int8 NULL,
    src_nm varchar NULL
);

CREATE TABLE IF NOT EXISTS uat_ods.stat_edo_out_r12_2024 (
    "Код ОЕ" varchar NULL,
    "Наименование ОЕ" varchar NULL,
    "Источник" varchar NULL,
    "Класс СФ" varchar NULL,
    "Тип СФ" varchar NULL,
    "Дата ГК" varchar NULL,
    "Дата транзакции" varchar NULL,
    "Номер транзакции" varchar NULL,
    "Дата/время создания транзакции" varchar NULL,
    "Наименование заказчика" varchar NULL,
    "Получатель счета: Номер" varchar NULL,
    "Получатель счета: ИНН" varchar NULL,
    "Получатель счета: Адрес" varchar NULL,
    "ФЛ/ЮЛ" varchar NULL,
    "Номер договора" varchar NULL,
    "Системный номер договора" varchar NULL,
    "Дата заключения договора" varchar NULL,
    "Куратор договора" varchar NULL,
    "Ссылка" varchar NULL,
    "Код налога" varchar NULL,
    "Сумма транзакции" numeric(18,2) NULL, -- ИЗМЕНЕНО на numeric для надежности
    "Счет дохода: бухсчет" varchar NULL,
    "Счет дохода: ЦФО" varchar NULL,
    "Счет дохода: тип контрагента" varchar NULL,
    "Завершена" varchar NULL,
    "Создан учет" varchar NULL,
    "Статус транзакции" varchar NULL,
    "Логин создателя транзакции" varchar NULL,
    "Подразделение создавшего транзакцию" varchar NULL,
    "Категория вложенного документа" varchar NULL,
    "Описание вложения" varchar NULL,
    "Дата вложения" varchar NULL,
    "Кем вложено" varchar NULL,
    "Подразделение создавшего вложения" varchar NULL,
    "Штрих-код" varchar NULL,
    "Статус вложения" varchar NULL,
    "Время рассылки по ПУД" varchar NULL,
    "Дата/время Тр. завершена" varchar NULL,
    "Список документов при завершении" varchar NULL,
    "Текущий список документов" varchar NULL,
    "Оператор ЭДО" varchar NULL,
    "ЭДО/БМ/ЕИС" varchar NULL,
    "Макросегмент" varchar NULL,
    "Период" date NULL
);

CREATE TABLE IF NOT EXISTS uat_ods.stat_edo_out_r12_new_202512161028 (LIKE uat_ods.stat_edo_out_r12_2024 INCLUDING ALL);

CREATE TABLE IF NOT EXISTS uat_ods.stat_edo_out_segment_mapping (
    seg_key varchar NULL,
    "Тип КА" varchar NULL,
    "Тип" varchar NULL,
    "Макросегмент" varchar NULL,
    "Сегмент" varchar NULL,
    "Тип КА новый" varchar NULL
);

-- 3. Базовые справочники и факты
CREATE TABLE IF NOT EXISTS dim_departments (dept_id INT PRIMARY KEY, dept_name VARCHAR(100), cost_center VARCHAR(50));
CREATE TABLE IF NOT EXISTS dim_employees (emp_id INT PRIMARY KEY, full_name VARCHAR(150), dept_id INT, position VARCHAR(100), email VARCHAR(100));
CREATE TABLE IF NOT EXISTS fact_reports_catalog (report_id INT PRIMARY KEY, report_name VARCHAR(200), owner_emp_id INT, system VARCHAR(50), refresh_frequency VARCHAR(50), last_refresh_date DATE);
CREATE TABLE IF NOT EXISTS fact_sales (transaction_id VARCHAR(50) PRIMARY KEY, sale_date DATE, client_type VARCHAR(50), region VARCHAR(100), manager_emp_id INT, amount_rub NUMERIC(15, 2));
CREATE TABLE IF NOT EXISTS fact_edo_documents (doc_id VARCHAR(50) PRIMARY KEY, gl_date DATE, doc_type VARCHAR(100), initiator_emp_id INT, chrg_sum NUMERIC(15, 2), status VARCHAR(50));
CREATE TABLE IF NOT EXISTS fact_msp_tickets (ticket_id VARCHAR(50) PRIMARY KEY, created_date DATE, author_emp_id INT, category VARCHAR(100), priority VARCHAR(50), status VARCHAR(50));