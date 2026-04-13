# 📋 Task Manager API

Полнофункциональный REST API для управления задачами, категориями и тегами, построенный на Django и Django REST Framework.

## ✨ Возможности

- ✅ CRUD операции для задач, категорий и тегов
- ✅ Фильтрация по статусу, категории и тегам
- ✅ Полнотекстовый поиск по названию и описанию
- ✅ Сортировка по дате создания, статусу и названию
- ✅ Подробная API документация со Swagger/Redoc
- ✅ Админ-панель с Jazzmin
- ✅ CORS поддержка для cross-origin запросов
- ✅ Docker контейнеризация
- ✅ Пагинация результатов

## 📦 Требования

- Python 3.10+
- Django 5.2+
- Django REST Framework
- PostgreSQL/SQLite (по выбору)

## 🚀 Быстрый старт

### 1️⃣ Клонирование и установка

```bash
# Клонируйте репозиторий
git clone <your-repo-url>
cd task_manager

# Создайте виртуальное окружение
python -m venv venv

# Активируйте виртуальное окружение
# На Linux/Mac:
source venv/bin/activate
# На Windows:
venv\Scripts\activate

# Установите зависимости
pip install -r requirements.txt
```

### 2️⃣ Конфигурация окружения

```bash
# Создайте файл .env на основе .env.example
cp .env.example .env

# Отредактируйте .env с вашими значениями
nano .env
```

**Переменные окружения:**
```
SECRET_KEY=your-secret-key-here
DEBUG=True  # Установите False в production
ALLOWED_HOSTS=localhost,127.0.0.1

# Настройки БД (по умолчанию SQLite)
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3

# CORS (для frontend приложений)
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000
```

### 3️⃣ Инициализация БД

```bash
# Примените миграции
python manage.py migrate

# Создайте суперпользователя для админ-панели
python manage.py createsuperuser

# (Опционально) Загрузите тестовые данные
python manage.py loaddata tasks/fixtures/sample_data.json
```

### 4️⃣ Запуск сервера

#### Локальное развитие:
```bash
python manage.py runserver
```

Сервер будет доступен на `http://localhost:8000`

#### С использованием Docker:
```bash
# Соберите и запустите контейнеры
docker-compose up -d

# Примените миграции
docker-compose exec web python manage.py migrate

# Создайте суперпользователя
docker-compose exec web python manage.py createsuperuser
```

## 📚 API Документация

### Доступ к документации

| Инструмент | URL |
|-----------|-----|
| Swagger UI | http://localhost:8000/api/v1/swagger/ |
| Redoc | http://localhost:8000/api/v1/redoc/ |
| Admin Panel | http://localhost:8000/admin/ |

### API Endpoints

#### Задачи (Tasks)
```
GET    /api/v1/tasks/              # Получить список всех задач
POST   /api/v1/tasks/              # Создать новую задачу
GET    /api/v1/tasks/<id>/         # Получить детали задачи
PUT    /api/v1/tasks/<id>/         # Обновить задачу полностью
PATCH  /api/v1/tasks/<id>/         # Обновить часть полей задачи
DELETE /api/v1/tasks/<id>/         # Удалить задачу
```

#### Категории (Categories)
```
GET    /api/v1/categories/         # Получить список категорий
POST   /api/v1/categories/         # Создать новую категорию
GET    /api/v1/categories/<id>/    # Получить детали категории
PUT    /api/v1/categories/<id>/    # Обновить категорию
DELETE /api/v1/categories/<id>/    # Удалить категорию
```

#### Теги (Tags)
```
GET    /api/v1/tags/               # Получить список тегов
POST   /api/v1/tags/               # Создать новый тег
GET    /api/v1/tags/<id>/          # Получить детали тега
PUT    /api/v1/tags/<id>/          # Обновить тег
DELETE /api/v1/tags/<id>/          # Удалить тег
```

### Примеры запросов

#### Создание задачи
```bash
curl -X POST http://localhost:8000/api/v1/tasks/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Купить молоко",
    "description": "Зайти в магазин и купить молоко",
    "status": "pending",
    "category_id": 1,
    "tag_ids": [1, 2]
  }'
```

#### Получение списка задач с фильтрацией
```bash
# Фильтр по статусу
curl "http://localhost:8000/api/v1/tasks/?status=in_progress"

# Фильтр по категории
curl "http://localhost:8000/api/v1/tasks/?category=1"

# Полнотекстовый поиск
curl "http://localhost:8000/api/v1/tasks/?search=молоко"

# Сортировка
curl "http://localhost:8000/api/v1/tasks/?ordering=-created_at"

# Комбинированная фильтрация
curl "http://localhost:8000/api/v1/tasks/?status=pending&category=1&search=milk&ordering=title"
```

#### Обновление задачи
```bash
curl -X PATCH http://localhost:8000/api/v1/tasks/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "status": "done",
    "title": "Задача выполнена"
  }'
```

## 🏗️ Структура проекта

```
task_manager/
├── config/                  # Основные настройки Django
│   ├── settings.py         # Конфигурация проекта
│   ├── urls.py             # URL маршруты
│   ├── wsgi.py             # WSGI для deployment
│   └── asgi.py             # ASGI для async
├── tasks/                   # Основное приложение
│   ├── models.py           # Модели БД (Category, Task, Tag)
│   ├── serializers.py      # Сериализаторы для API
│   ├── views.py            # API views/endpoints
│   ├── urls.py             # URL маршруты приложения
│   ├── admin.py            # Конфиг админ-панели
│   ├── migrations/         # Миграции БД
│   └── tests.py            # Тесты
├── requirements.txt        # Зависимости Python
├── Dockerfile              # Docker конфиг
├── docker-compose.yaml     # Docker Compose конфиг
├── .env.example            # Шаблон переменных окружения
├── .gitignore              # Исключение из git
└── manage.py               # Django команды
```

## 📊 Модели данных

### Category (Категория)
```python
- id: Уникальный идентификатор
- name: Название категории (уникальное, макс. 100 символов)
- slug: URL-friendly версия имени
```

### Task (Задача)
```python
- id: Уникальный идентификатор
- title: Название задачи (макс. 100 символов)
- description: Полное описание задачи
- status: Статус (pending, in_progress, done)
- created_at: Дата/время создания
- updated_at: Дата/время последнего обновления
- category: Связь на Category (внешний ключ)
- tags: Связь на Tag (many-to-many)
```

### Tag (Тег)
```python
- id: Уникальный идентификатор
- name: Название тега (уникальное, макс. 50 символов)
```

## 🔒 Безопасность

В production используйте:

```env
DEBUG=False
SECRET_KEY=<generate-secure-key>
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
CORS_ALLOWED_ORIGINS=https://your-domain.com
```

Генерируйте SECRET_KEY:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

## 🧪 Тестирование

```bash
# Запустите тесты
python manage.py test

# С покрытием кода
pip install coverage
coverage run --source='tasks' manage.py test
coverage report
```

## 🐳 Docker Deployment

```bash
# Соберите образ
docker build -t task-manager:latest .

# Запустите контейнер
docker run -p 8000:8000 --env-file .env task-manager:latest

# Используя docker-compose
docker-compose up -d
```

## 📋 Установленные пакеты

| Пакет | Версия | Описание |
|-------|--------|---------|
| Django | 5.2+ | Web framework |
| DRF | 3.17+ | REST API framework |
| django-cors-headers | 4.5+ | CORS поддержка |
| django-filter | 25.2+ | Фильтрация в API |
| drf-yasg | 1.21+ | Swagger/Redoc документация |
| django-jazzmin | 3.0+ | Admin UI |
| drf-jazzmin | - | Интеграция с admin |
| gunicorn | 23.0+ | WSGI server |
| python-decouple | 3.8+ | Управление переменными |
| Pillow | 12.2+ | Image processing |

## 🚦 Статусы задач

- **pending** - Ожидание начала
- **in_progress** - В процессе выполнения  
- **done** - Завершено

## 🤝 Вклад

Приветствуются pull requests! Для больших изменений сначала откройте issue.

## 📝 Лицензия

MIT License

## 📧 Поддержка

Для вопросов и поддержки свяжитесь с разработчиком.

---

**Последнее обновление:** Апрель 2026
