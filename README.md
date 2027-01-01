# Приложение приветствий на Django

Небольшое веб-приложение: посетитель вводит имя на главной странице и получает приветствие.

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
