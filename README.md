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

Примеры запросов

1. Проверка состояния API

Запрос:

```http
GET http://localhost:8000/health

## Запуск проекта

Для запуска проекта необходимы Docker и Docker Compose.

### 1. Клонирование репозитория

```bash
git clone https://github.com/Danya603/taskflow-api.git
cd taskflow-api
```

2. Настройка переменных окружения

Создайте файл `.env` на основе `.env.example` и укажите параметры подключения к PostgreSQL.

Файл `.env` содержит настройки окружения и не должен публиковаться в репозитории.

3. Запуск приложения

Выполните команду:

```bash
docker compose up --build -d
```

Docker Compose запустит API и PostgreSQL. При запуске API миграции Alembic применяются автоматически.

4. Документация API

После запуска приложения интерактивная документация Swagger доступна по адресу:

http://localhost:8000/docs

Альтернативная документация:

http://localhost:8000/redoc

Примеры запросов

Проверка состояния API

```http
GET http://localhost:8000/health
```

Пример ответа:

```json
{
  "status": "ok",
  "database": "connected"
}
```

Получение списка проектов

```http
GET http://localhost:8000/v1/projects
```

Запрос возвращает список проектов, сохранённых в базе данных.

Создание проекта

```http
POST http://localhost:8000/v1/projects
Content-Type: application/json
```

Тело запроса:

```json
{
  "name": "Новый проект",
  "description": "Описание нового проекта"
}
```

При успешном создании API возвращает статус `201 Created` и данные созданного проекта.

Остановка проекта

Для остановки контейнеров выполните:

```bash
docker compose down
```

Данные PostgreSQL сохраняются в именованном Docker volume и не удаляются при обычной остановке контейнеров.

Не используйте параметр `-v`, если не хотите удалять данные базы.
