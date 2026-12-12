import re

_EDGE_BLANKS = re.compile(r"^[\s\u2800]+|[\s\u2800]+$")


def normalize_tag(text: str) -> str:
    """Убирает пробельные символы по краям и приводит тег к нижнему регистру.

    U+2800 (Braille Pattern Blank) тоже считается невидимым пробелом по краям:
    он используется в примере из задания. Внутренние пробелы не изменяются.
    """
    normalized = _EDGE_BLANKS.sub("", text).lower()
    if not normalized:
        raise ValueError("Тег не должен быть пустым после удаления пробелов.")
    return normalized
