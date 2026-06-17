import yaml
from pathlib import Path

def load_metadata(file_path: str = "app/mrp/metadata.yaml") -> dict:
    """Читает YAML файл с описанием структуры БД."""
    path = Path(file_path)
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def build_mrp_context() -> str:
    """
    Формирует системный промпт для LLM на основе метаданных БД.
    Возвращает строку, которую агент прочитает перед написанием SQL.
    """
    metadata = load_metadata()
    if not metadata:
        return "Метаданные БД не найдены."

    context_lines = [
        "Тебе доступна следующая структура базы данных:",
        "Используй ТОЛЬКО эти таблицы и колонки для генерации SQL.\n"
    ]
    
    for schema_name, schema_info in metadata.get("schemas", {}).items():
        context_lines.append(f"### Схема: {schema_name}")
        context_lines.append(f"Назначение: {schema_info.get('description', '')}")
        
        for table_name, table_info in schema_info.get("tables", {}).items():
            context_lines.append(f"\nТаблица: {schema_name}.{table_name}")
            context_lines.append(f"Описание: {table_info.get('description', '')}")
            context_lines.append(f"Бизнес-владелец: {table_info.get('owner', 'Не указан')}")
            context_lines.append("Колонки:")
            
            for col_name, col_desc in table_info.get("columns", {}).items():
                context_lines.append(f"  - \"{col_name}\": {col_desc}")

    context_lines.append("\nЕсли пользователь спрашивает, кто владелец отчета, используй поле 'Бизнес-владелец'.")
    return "\n".join(context_lines)

# Для проверки можно запустить файл напрямую:
if __name__ == "__main__":
    print(build_mrp_context())