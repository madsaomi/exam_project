# exam_project

Веб-приложение на Django (приложения: `about`, `accounts`, `contact`, `menu`, `news`, `staff`).

## Локальный запуск

```sh
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Деплой рассчитан на WSGI/Railway (`Procfile`, `railway.json`).
