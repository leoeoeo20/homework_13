def normalize_tag(text: str) -> str:
    """Обрезает пробелы по краям и приводит тег к нижнему регистру."""
    return text.strip().lower()
