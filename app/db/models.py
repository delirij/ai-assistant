from typing import Optional
import uuid
from sqlalchemy import (
    BigInteger, Boolean, Date, Double, Integer, 
    Numeric, SmallInteger, String, Uuid
)
from sqlalchemy.orm import Mapped, mapped_column
from app.db.database import Base

# --- ТАБЛИЦЫ ФАКТОВ (ОСНОВНЫЕ ДАННЫЕ) ---

class StatEdoOutR12New(Base):
    """Полная модель r12_new: 45 колонок"""
    __tablename__ = 'stat_edo_out_r12_new'
    __table_args__ = {'schema': 'uat_ods'}

    # Назначаем 'Номер транзакции' ключом для работы ORM
    transaction_number: Mapped[str] = mapped_column("Номер транзакции", String, primary_key=True)
    oe_code: Mapped[Optional[str]] = mapped_column("Код ОЕ", String)
    oe_name: Mapped[Optional[str]] = mapped_column("Наименование ОЕ", String)
    source: Mapped[Optional[str]] = mapped_column("Источник", String)
    sf_class: Mapped[Optional[str]] = mapped_column("Класс СФ", String)
    sf_type: Mapped[Optional[str]] = mapped_column("Тип СФ", String)
    gl_date: Mapped[Optional[str]] = mapped_column("Дата ГК", String)
    transaction_date: Mapped[Optional[str]] = mapped_column("Дата транзакции", String)
    creation_datetime: Mapped[Optional[str]] = mapped_column("Дата/время создания транзакции", String)
    customer_name: Mapped[Optional[str]] = mapped_column("Наименование заказчика", String)
    recipient_number: Mapped[Optional[str]] = mapped_column("Получатель счета: Номер", String)
    recipient_inn: Mapped[Optional[str]] = mapped_column("Получатель счета: ИНН", String)
    recipient_address: Mapped[Optional[str]] = mapped_column("Получатель счета: Адрес", String)
    legal_entity_type: Mapped[Optional[str]] = mapped_column("ФЛ/ЮЛ", String)
    contract_number: Mapped[Optional[str]] = mapped_column("Номер договора", String)
    system_contract_number: Mapped[Optional[str]] = mapped_column("Системный номер договора", String)
    contract_date: Mapped[Optional[str]] = mapped_column("Дата заключения договора", String)
    contract_curator: Mapped[Optional[str]] = mapped_column("Куратор договора", String)
    reference: Mapped[Optional[str]] = mapped_column("Ссылка", String)
    tax_code: Mapped[Optional[str]] = mapped_column("Код налога", String)
    sum_transaction: Mapped[Optional[float]] = mapped_column("Сумма транзакции", Double)
    income_acc_buh: Mapped[Optional[str]] = mapped_column("Счет дохода: бухсчет", String)
    income_acc_cfo: Mapped[Optional[str]] = mapped_column("Счет дохода: ЦФО", String)
    counterparty_type: Mapped[Optional[str]] = mapped_column("Счет дохода: тип контрагента", String)
    is_completed: Mapped[Optional[str]] = mapped_column("Завершена", String)
    is_accounting_created: Mapped[Optional[str]] = mapped_column("Создан учет", String)
    transaction_status: Mapped[Optional[str]] = mapped_column("Статус транзакции", String)
    creator_login: Mapped[Optional[str]] = mapped_column("Логин создателя транзакции", String)
    creator_department: Mapped[Optional[str]] = mapped_column("Подразделение создавшего транзакцию", String)
    doc_category: Mapped[Optional[str]] = mapped_column("Категория вложенного документа", String)
    attachment_desc: Mapped[Optional[str]] = mapped_column("Описание вложения", String)
    attachment_date: Mapped[Optional[str]] = mapped_column("Дата вложения", String)
    attached_by: Mapped[Optional[str]] = mapped_column("Кем вложено", String)
    attachment_department: Mapped[Optional[str]] = mapped_column("Подразделение создавшего вложения", String)
    barcode: Mapped[Optional[str]] = mapped_column("Штрих-код", String)
    attachment_status: Mapped[Optional[str]] = mapped_column("Статус вложения", String)
    pud_mailing_time: Mapped[Optional[str]] = mapped_column("Время рассылки по ПУД", String)
    completed_at: Mapped[Optional[str]] = mapped_column("Дата/время Тр. завершена", String)
    completion_docs: Mapped[Optional[str]] = mapped_column("Список документов при завершении", String)
    current_docs: Mapped[Optional[str]] = mapped_column("Текущий список документов", String)
    edo_operator: Mapped[Optional[str]] = mapped_column("Оператор ЭДО", String)
    edo_bm_eis: Mapped[Optional[str]] = mapped_column("ЭДО/БМ/ЕИС", String)
    macro_segment: Mapped[Optional[str]] = mapped_column("Макросегмент", String)
    load_type: Mapped[Optional[str]] = mapped_column("Тип загрузки", String)
    period: Mapped[Optional[Date]] = mapped_column("Период", Date)


class StatEdoOutR122024(Base):
    """Модель r12_2024: 44 колонки"""
    __tablename__ = 'stat_edo_out_r12_2024'
    __table_args__ = {'schema': 'uat_ods'}

    transaction_number: Mapped[str] = mapped_column("Номер транзакции", String, primary_key=True)
    oe_code: Mapped[Optional[str]] = mapped_column("Код ОЕ", String)
    oe_name: Mapped[Optional[str]] = mapped_column("Наименование ОЕ", String)
    source: Mapped[Optional[str]] = mapped_column("Источник", String)
    sf_class: Mapped[Optional[str]] = mapped_column("Класс СФ", String)
    sf_type: Mapped[Optional[str]] = mapped_column("Тип СФ", String)
    gl_date: Mapped[Optional[str]] = mapped_column("Дата ГК", String)
    transaction_date: Mapped[Optional[str]] = mapped_column("Дата транзакции", String)
    creation_datetime: Mapped[Optional[str]] = mapped_column("Дата/время создания транзакции", String)
    customer_name: Mapped[Optional[str]] = mapped_column("Наименование заказчика", String)
    recipient_number: Mapped[Optional[str]] = mapped_column("Получатель счета: Номер", String)
    recipient_inn: Mapped[Optional[str]] = mapped_column("Получатель счета: ИНН", String)
    recipient_address: Mapped[Optional[str]] = mapped_column("Получатель счета: Адрес", String)
    legal_entity_type: Mapped[Optional[str]] = mapped_column("ФЛ/ЮЛ", String)
    contract_number: Mapped[Optional[str]] = mapped_column("Номер договора", String)
    system_contract_number: Mapped[Optional[str]] = mapped_column("Системный номер договора", String)
    contract_date: Mapped[Optional[str]] = mapped_column("Дата заключения договора", String)
    contract_curator: Mapped[Optional[str]] = mapped_column("Куратор договора", String)
    reference: Mapped[Optional[str]] = mapped_column("Ссылка", String)
    tax_code: Mapped[Optional[str]] = mapped_column("Код налога", String)
    sum_transaction: Mapped[Optional[float]] = mapped_column("Сумма транзакции", Double)
    income_acc_buh: Mapped[Optional[str]] = mapped_column("Счет дохода: бухсчет", String)
    income_acc_cfo: Mapped[Optional[str]] = mapped_column("Счет дохода: ЦФО", String)
    counterparty_type: Mapped[Optional[str]] = mapped_column("Счет дохода: тип контрагента", String)
    is_completed: Mapped[Optional[str]] = mapped_column("Завершена", String)
    is_accounting_created: Mapped[Optional[str]] = mapped_column("Создан учет", String)
    transaction_status: Mapped[Optional[str]] = mapped_column("Статус транзакции", String)
    creator_login: Mapped[Optional[str]] = mapped_column("Логин создателя транзакции", String)
    creator_department: Mapped[Optional[str]] = mapped_column("Подразделение создавшего транзакцию", String)
    doc_category: Mapped[Optional[str]] = mapped_column("Категория вложенного документа", String)
    attachment_desc: Mapped[Optional[str]] = mapped_column("Описание вложения", String)
    attachment_date: Mapped[Optional[str]] = mapped_column("Дата вложения", String)
    attached_by: Mapped[Optional[str]] = mapped_column("Кем вложено", String)
    attachment_department: Mapped[Optional[str]] = mapped_column("Подразделение создавшего вложения", String)
    barcode: Mapped[Optional[str]] = mapped_column("Штрих-код", String)
    attachment_status: Mapped[Optional[str]] = mapped_column("Статус вложения", String)
    pud_mailing_time: Mapped[Optional[str]] = mapped_column("Время рассылки по ПУД", String)
    completed_at: Mapped[Optional[str]] = mapped_column("Дата/время Тр. завершена", String)
    completion_docs: Mapped[Optional[str]] = mapped_column("Список документов при завершении", String)
    current_docs: Mapped[Optional[str]] = mapped_column("Текущий список документов", String)
    edo_operator: Mapped[Optional[str]] = mapped_column("Оператор ЭДО", String)
    edo_bm_eis: Mapped[Optional[str]] = mapped_column("ЭДО/БМ/ЕИС", String)
    macro_segment: Mapped[Optional[str]] = mapped_column("Макросегмент", String)
    period: Mapped[Optional[Date]] = mapped_column("Период", Date)

# --- ТАБЛИЦЫ СТАТИСТИКИ (2023-2024) ---

class StatEdoOut2023(Base):
    __tablename__ = 'stat_edo_out_2023'
    __table_args__ = {'schema': 'uat_ods'}

    acc_num: Mapped[str] = mapped_column(String, primary_key=True)
    period: Mapped[Optional[Date]] = mapped_column(Date)
    branch_key: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)
    src_id: Mapped[Optional[int]] = mapped_column(SmallInteger)
    segment_key: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)
    delivery_type_key: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)
    clnt_key: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)
    chrg_sum: Mapped[Optional[float]] = mapped_column(Numeric)
    chrg_adj_sum: Mapped[Optional[float]] = mapped_column(Numeric)
    frc_code: Mapped[Optional[str]] = mapped_column(String)
    is_new_acc: Mapped[Optional[bool]] = mapped_column(Boolean)
    ctr_num: Mapped[Optional[str]] = mapped_column(String)

class StatEdoOut2024(Base):
    __tablename__ = 'stat_edo_out_2024'
    __table_args__ = {'schema': 'uat_ods'}

    acc_num: Mapped[str] = mapped_column(String, primary_key=True)
    period: Mapped[Optional[Date]] = mapped_column(Date)
    branch_key: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)
    src_id: Mapped[Optional[int]] = mapped_column(SmallInteger)
    segment_key: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)
    delivery_type_key: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)
    clnt_key: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)
    chrg_sum: Mapped[Optional[float]] = mapped_column(Numeric)
    chrg_adj_sum: Mapped[Optional[float]] = mapped_column(Numeric)
    frc_code: Mapped[Optional[str]] = mapped_column(String)
    is_new_acc: Mapped[Optional[bool]] = mapped_column(Boolean)
    ctr_num: Mapped[Optional[str]] = mapped_column(String)

# --- СПРАВОЧНИКИ ---

class StatEdoOutDimDlvTp(Base):
    __tablename__ = 'stat_edo_out_DIM_EDO_DLV_TP'
    __table_args__ = {'schema': 'uat_ods'}
    dlv_tp_etln_key: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True)
    dlv_tp_etln_nm: Mapped[Optional[str]] = mapped_column(String)
    edo_dlv_tp_etln_nm: Mapped[Optional[str]] = mapped_column(String)

class StatEdoOutB2cGroup(Base):
    __tablename__ = 'stat_edo_out_b2c_group'
    __table_args__ = {'schema': 'uat_ods'}
    period: Mapped[Date] = mapped_column(Date, primary_key=True)
    branch_key: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)
    src_id: Mapped[Optional[int]] = mapped_column(SmallInteger)
    segment_key: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)
    delivery_type_key: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)
    countrows: Mapped[Optional[int]] = mapped_column(Integer)

class StatEdoOutDimBrn(Base):
    __tablename__ = 'stat_edo_out_dim_brn'
    __table_args__ = {'schema': 'uat_ods'}
    brn_key: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True)
    brn_code: Mapped[Optional[str]] = mapped_column(String)
    mrf_brn_code: Mapped[Optional[int]] = mapped_column(SmallInteger)

class StatEdoOutDimSrc(Base):
    __tablename__ = 'stat_edo_out_dim_src'
    __table_args__ = {'schema': 'uat_ods'}
    src_key: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    src_nm: Mapped[Optional[str]] = mapped_column(String)

class StatEdoOutSegmentMapping(Base):
    __tablename__ = 'stat_edo_out_segment_mapping'
    __table_args__ = {'schema': 'uat_ods'}
    seg_key: Mapped[str] = mapped_column(String, primary_key=True)
    ka_type: Mapped[Optional[str]] = mapped_column("Тип КА", String)
    type: Mapped[Optional[str]] = mapped_column("Тип", String)
    macro_segment: Mapped[Optional[str]] = mapped_column("Макросегмент", String)
    segment: Mapped[Optional[str]] = mapped_column("Сегмент", String)
    ka_type_new: Mapped[Optional[str]] = mapped_column("Тип КА новый", String)