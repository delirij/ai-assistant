-- uat_ods.stat_edo_out_2023 определение

-- Drop table

-- DROP TABLE uat_ods.stat_edo_out_2023;

CREATE SCHEMA IF NOT EXISTS uat_ods;

CREATE TABLE uat_ods.stat_edo_out_2023 (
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

-- uat_ods.stat_edo_out_2024 определение

-- Drop table

-- DROP TABLE uat_ods.stat_edo_out_2024;

CREATE TABLE uat_ods.stat_edo_out_2024 (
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

-- uat_ods."stat_edo_out_DIM_EDO_DLV_TP" определение

-- Drop table

-- DROP TABLE uat_ods."stat_edo_out_DIM_EDO_DLV_TP";

CREATE TABLE uat_ods."stat_edo_out_DIM_EDO_DLV_TP" (
	dlv_tp_etln_key uuid NULL,
	dlv_tp_etln_nm varchar NULL,
	edo_dlv_tp_etln_nm varchar NULL
);

-- uat_ods.stat_edo_out_b2c_group определение

-- Drop table

-- DROP TABLE uat_ods.stat_edo_out_b2c_group;

CREATE TABLE uat_ods.stat_edo_out_b2c_group (
	"period" date NULL,
	branch_key uuid NULL,
	src_id int2 NULL,
	segment_key uuid NULL,
	delivery_type_key uuid NULL,
	countrows int4 NULL
);

-- uat_ods.stat_edo_out_dim_brn определение

-- Drop table

-- DROP TABLE uat_ods.stat_edo_out_dim_brn;

CREATE TABLE uat_ods.stat_edo_out_dim_brn (
	brn_key uuid NOT NULL,
	brn_code varchar NULL,
	mrf_brn_code int2 NULL,
	CONSTRAINT stat_edo_out_dim_brn_pkey PRIMARY KEY (brn_key)
);

-- uat_ods.stat_edo_out_dim_src определение

-- Drop table

-- DROP TABLE uat_ods.stat_edo_out_dim_src;

CREATE TABLE uat_ods.stat_edo_out_dim_src (
	src_key int8 NULL,
	src_nm varchar NULL
);

-- uat_ods.stat_edo_out_r12_2024 определение

-- Drop table

-- DROP TABLE uat_ods.stat_edo_out_r12_2024;

CREATE TABLE uat_ods.stat_edo_out_r12_2024 (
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
	"Сумма транзакции" float8 NULL,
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

-- uat_ods.stat_edo_out_r12_new определение

-- Drop table

-- DROP TABLE uat_ods.stat_edo_out_r12_new;

CREATE TABLE uat_ods.stat_edo_out_r12_new (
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
	"Сумма транзакции" float8 NULL,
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
	"Тип загрузки" varchar NULL,
	"Период" date NULL
);

-- uat_ods.stat_edo_out_segment_mapping определение

-- Drop table

-- DROP TABLE uat_ods.stat_edo_out_segment_mapping;

CREATE TABLE uat_ods.stat_edo_out_segment_mapping (
	seg_key varchar NULL,
	"Тип КА" varchar NULL,
	"Тип" varchar NULL,
	"Макросегмент" varchar NULL,
	"Сегмент" varchar NULL,
	"Тип КА новый" varchar NULL
);