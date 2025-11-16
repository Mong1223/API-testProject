# FastAPI Test Task

Простое CRUD API, реализованное с использованием FastAPI и Pydantic.

## Установка

Рекомендуется использовать виртуальное окружение.

```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

## Запуск приложения

```bash
uvicorn app.main:app --reload
```
## Доступ
Приложение будет доступно по адресу:

http://127.0.0.1:8000/
 — корневой эндпоинт

http://127.0.0.1:8000/docs
 — Swagger UI (документация)

http://127.0.0.1:8000/redoc
 — ReDoc документация

## Эндпоинты

### GET /items
Получить список сущностей.

Query-параметры:
    
*   name (string, необязательный) — фильтрация по подстроке в имени.

*   skip (int, ≥ 0) — сколько элементов пропустить.

*   limit (int, 1–1000) — максимальное количество элементов.

### GET /items/{item_id}
Получить одну сущность по id.

### POST /items
Создать новую сущность

### PUT /items/{item_id}
Обновить существующую сущность по id.

### DELETE /items/{item_id}
Удалить сущность по id.

## Проверка

Все эндпоинты можно тестировать через Swagger UI по адресу:
* http://127.0.0.1:8000/docs

## Запуск через Docker

Сборка образа:
```bash
docker build -t fastapi-test .
```

Запуск контейнера:
```bash
docker run -p 8000:8000 fastapi-test
```
Проверка доступа:
* http://localhost:8000/docs
* http://localhost:8000
