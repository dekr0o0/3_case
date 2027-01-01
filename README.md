# Приложение приветствий на Django

Небольшое веб-приложение: посетитель вводит имя на главной странице и получает приветствие.

## Как устроено приложение

1. `greeting_site/settings.py` подключает приложение `greetings`, SQLite и стандартный `CsrfViewMiddleware`.
2. `greetings/models.py` объявляет модель `UserName` с полем `name`. Миграция `greetings/migrations/0001_initial.py` создаёт таблицу.
3. `greetings/forms.py` описывает `UserNameForm`: форма проверяет обязательность имени и ограничение в 255 символов.
4. `greetings/views.py` обрабатывает главную страницу. Валидная форма сохраняется в базу, после чего показывается приветствие; ошибки выводятся рядом с полем.
5. `greetings/templates/greetings/home.html` содержит HTML-форму и `{% csrf_token %}`. Стили подключены из `greetings/static/greetings/css/style.css`.
6. `greetings/tests.py` проверяет форму, сохранение имени, обработку ошибок и отказ POST-запросу без CSRF-токена.

Чтобы пересоздать миграции после изменения модели, выполните:

```powershell
python manage.py makemigrations
python manage.py migrate
```

## Запуск

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте http://127.0.0.1:8000/ в браузере.

## Проверки

```powershell
python manage.py test
```
