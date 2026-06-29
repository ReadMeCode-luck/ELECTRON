# Электрон — Интернет-магазин

Django-проект на PostgreSQL. DNS-стиль: каталог, карточки товаров, поиск, отзывы.

---

## Быстрый старт

### 1. Создать виртуальное окружение

```bash
python -m venv venv
venv\Scripts\activate       # Windows
# source venv/bin/activate  # Linux/Mac
```

### 2. Установить зависимости

```bash
pip install -r requirements.txt
```

### 3. Создать базу данных PostgreSQL

```sql
-- В psql или pgAdmin:
CREATE DATABASE postgres;  -- уже существует по умолчанию
-- Либо создайте отдельную БД:
CREATE DATABASE electron_shop;
-- и обновите NAME в settings.py
```

Настройки DB в `electron_shop/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'postgres',
        'USER': 'postgres',
        'PASSWORD': 'admin',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 4. Применить миграции

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Создать суперпользователя (для админки)

```bash
python manage.py createsuperuser
```

### 6. Заполнить демо-данными

```bash
python manage.py seed_data
```

### 7. Запустить сервер

```bash
python manage.py runserver
```

Открыть: **http://127.0.0.1:8000/**  
Админка: **http://127.0.0.1:8000/admin/**

---

## Структура страниц

| URL | Страница |
|-----|---------|
| `/` | Главная с баннерами и товарами |
| `/catalog/` | Каталог (все категории) |
| `/catalog/<slug>/` | Категория / подкатегория / листинг |
| `/catalog/product/<slug>/` | Карточка товара |
| `/api/search/?q=...` | API поиска (JSON) |
| `/admin/` | Панель управления |

## Что управляется через админку

- **Баннеры (слайдер)** — Страницы → Баннеры
- **Промо-карточки** — Страницы → Промо-баннеры
- **Категории** — Каталог → Категории (дерево: корень → подкат → листья)
- **Товары** — Каталог → Товары (название, цена, фото, галерея, характеристики)
- **Характеристики** — добавляются инлайн прямо в карточке товара
- **Отзывы** — Отзывы → Отзывы (модерация: поставить галочку «Одобрен»)
- **Настройки сайта** — Страницы → Настройки сайта

## Структура приложений

```
apps/
├── catalog/     # Категории, товары, характеристики, поиск API
├── reviews/     # Отзывы покупателей
└── pages/       # Главная страница, баннеры, настройки сайта
```

## Технологии

- Django 6 + PostgreSQL
- django-debug-toolbar (в /admin/)
- django-image-uploader-widget (галерея товаров)
- Django REST Framework (API поиска)
- django-autoslug (автоматические URL-слаги)
- Vanilla JS (поиск autocomplete, слайдеры, галерея)
- Responsive CSS (мобильная верстка)
