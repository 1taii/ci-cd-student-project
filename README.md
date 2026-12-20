# CI/CD Student Project

![CI Status](https://github.com/1taii/ci-cd-student-project/actions/workflows/ci.yml/badge.svg)

Простой проект для демонстрации CI/CD pipeline с автоматическим тестированием.

## Структура проекта

- `src/calculator.py` — класс Calculator (арифметические операции)
- `tests/test_calculator.py` — модульные тесты (pytest)
- `requirements.txt` — зависимости для тестов
- `.github/workflows/ci.yml` — CI workflow GitHub Actions

## Локальный запуск тестов

```bash
pip install -r requirements.txt
pytest tests/ -v
```
