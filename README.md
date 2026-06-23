# NewsBoard (оптимизация ленты)

## Описание
Лента новостей с поиском и комментариями. 30 статей.

## Запуск
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8010
```
Откройте http://127.0.0.1:8010/

Порт: 8010
Тема: Оптимизация запросов к БД (N+1 проблема)
