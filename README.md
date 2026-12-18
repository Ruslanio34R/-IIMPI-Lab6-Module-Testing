# ЛР 6 — Модульное тестирование

Складской учёт на Python. Тесты pytest, покрытие pytest-cov.

## Запуск
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest --cov=src --cov-branch --cov-report=term-missing --cov-report=xml --cov-report=html
```

[Отчёт](REPORT.md) · [Тесты](tests/test_inventory.py) · [CI](../../actions)

HTML-отчёт: `htmlcov/index.html`. CI публикует отчёты как артефакты.
