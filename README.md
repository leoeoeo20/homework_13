# homework_13 — нормализация тегов проекта

Учебный проект для проверки функции нормализации тегов.

## Требования

- убрать пробельные символы по краям тега;
- привести тег к нижнему регистру;
- сохранить внутренние пробелы без изменений;
- если после удаления пробелов строка пуста — вызвать `ValueError`.

## Функция

```python
from tags import normalize_tag

normalize_tag("  Python  ")  # "python"
```

## Тесты

Из корня проекта:

```bash
python -m unittest discover -s tests -v
```

## CI

Для pull request в `main` запускается GitHub Actions workflow `.github/workflows/checks.yml`:

- Ubuntu;
- Python 3.12;
- `python -m unittest discover -s tests -v`.

## Структура

```text
.
├── tags.py
├── tests/
│   └── test_tags.py
├── README.md
└── .gitignore
```
