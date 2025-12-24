# FastAPI Microservices Project

Проект состоит из двух микросервисов, реализованных с использованием **FastAPI**, **SQLite** и **Docker**:

1. **ToDo-сервис** — управление списком задач (CRUD).
2. **Сервис сокращения URL** — создание коротких ссылок и перенаправление.

Каждый сервис является отдельным FastAPI-приложением, упакованным в Docker-контейнер с использованием именованных томов для сохранения данных.

---

## 📁 Структура проекта

```
my-fastapi-project/
├── todo_app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── shorturl_app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── utils.py
│   ├── requirements.txt
│   └── Dockerfile
│
└── README.md
```

---

## 📝 ToDo-сервис

### Описание
Сервис предоставляет REST API для управления списком задач.  
Данные хранятся в базе **SQLite**, файл базы данных размещается в Docker-томе.

### Эндпоинты

| Метод | URL | Описание |
|------|-----|----------|
| POST | `/items` | Создание новой задачи |
| GET | `/items` | Получение списка всех задач |
| GET | `/items/{item_id}` | Получение задачи по ID |
| PUT | `/items/{item_id}` | Обновление задачи |
| DELETE | `/items/{item_id}` | Удаление задачи |

---

## 🔗 Сервис сокращения URL

### Описание
Сервис позволяет создавать короткие ссылки для длинных URL, выполнять перенаправление и получать информацию о сохранённой ссылке.

### Эндпоинты

| Метод | URL | Описание |
|------|-----|----------|
| POST | `/shorten` | Создание короткой ссылки |
| GET | `/{short_id}` | Перенаправление на полный URL |
| GET | `/stats/{short_id}` | Получение информации о ссылке |

---

## 🐳 Запуск через Docker

```bash
docker volume create todo_data
docker volume create shorturl_data

docker build -t <dockerhub_login>/todo-service:latest todo_app/
docker build -t <dockerhub_login>/shorturl-service:latest shorturl_app/

docker run -d -p 8000:80 -v todo_data:/app/data <dockerhub_login>/todo-service:latest
docker run -d -p 8001:80 -v shorturl_data:/app/data <dockerhub_login>/shorturl-service:latest
```

---

## 🛠 Используемые технологии

- Python 3.11
- FastAPI
- SQLite
- Docker
