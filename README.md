# Домашнее задание 6. Статический анализ и CI

Python-клиент для регистрации, авторизации и операций со счётом. Набор pytest включает модульные тесты, интеграционные тесты на моках и системные тесты с Java-сервером из исходного архива.

## Локальный запуск

Нужны Python 3.12 и Java 21. Команды для macOS и Linux выполняются из корня проекта.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ci.txt
bash scripts/static-analysis.sh
```

Сценарий выполняет Black, Flake8, проверку когнитивной сложности, Pyrefly, Vulture, Bandit и pytest по порядку. Он сохраняет команды, коды возврата и консольный вывод в `static-analysis-report.md`. Системные тесты сами запускают Java-сервер на свободном порту и создают отдельную временную базу.

## Отчёт

- [Аналитическая часть](reports/analysis.md) содержит разбор замечаний и обоснование изменений.
- Фактическая часть отображается в **Summary** запуска и скачивается в разделе **Artifacts** под именем `static-analysis-report`. [GitHub Actions](https://github.com/kurokolover/hw_testing/actions/workflows/static-analysis.yml)

Для дополнительного анализа тестов я запускала `vulture tests` и `bandit -r tests`. Результаты и классификация замечаний приведены в аналитической части.
