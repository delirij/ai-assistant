import yaml
from pathlib import Path

def load_metadata(file_path: str = "app/mrp/metadata.yaml") -> dict:
    """Читает YAML файл с описанием бизнес-правил."""
    path = Path(file_path)
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def build_mrp_context() -> str:
    """Собирает дополнительный контекст по бизнес-правилам для LLM."""
    metadata = load_metadata()
    if not metadata:
        return "Специфичные бизнес-правила не заданы."

    context_lines = [
        "### Дополнительный бизнес-контекст и описания таблиц:",
        "Используй эти знания для лучшего понимания данных, но опирайся на физическую схему БД.\n"
    ]

    for schema_name, schema_info in metadata.get("schemas", {}).items():
        for table_name, table_info in schema_info.get("tables", {}).items():
            context_lines.append(f"\nТаблица: {table_name}")

            if 'description' in table_info:
                context_lines.append(f"Описание: {table_info['description']}")
            if 'owner' in table_info:
                context_lines.append(f"Бизнес-владелец: {table_info['owner']}")

    context_lines.append("\nЕсли пользователь спрашивает, кто владелец отчета, используй поле 'Бизнес-владелец'.")
    return "\n".join(context_lines)

if __name__ == "__main__":
    print(build_mrp_context())