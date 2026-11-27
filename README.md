TaskFlow API

REST API для управления задачами команды.

Проект позволяет создавать и управлять пользователями, проектами, задачами, комментариями и метками. API предоставляет стандартные CRUD-операции для работы с данными.

Используемые технологии

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Docker и Docker Compose
- Pydantic

Основные возможности

- Управление пользователями
- Управление проектами
- Создание, просмотр, изменение и удаление задач
- Назначение задач пользователям
- Управление статусами и приоритетами задач
- Фильтрация задач по параметрам
- Сортировка задач
- Добавление комментариев к задачам
- Создание и управление метками
- Проверка состояния API и подключения к базе данных

Структура проекта

```text
pythonProject/
├── app/
│   ├── routers/
│   │   ├── users.py
│   │   ├── projects.py
│   │   ├── tasks.py
│   │   ├── comments.py
│   │   └── labels.py
│   ├── crud.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── main.py
├── alembic/
├── .env
├── .env.example
├── alembic.ini
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md