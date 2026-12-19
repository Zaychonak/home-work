# Каталог товаров

Приложение объединяет каталог товаров, категории и профили пользователей. Можно открыть карточку товара, поставить лайк и управлять собственными публикациями.

## Локальный запуск

Из корня проекта выполните команды в Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install Django Pillow
python manage.py migrate
python manage.py runserver
```

Откройте [локальный сервер](http://127.0.0.1:8000/). Откройте `/products/` для просмотра каталога или `/show_all_categories/` для выбора категории.
