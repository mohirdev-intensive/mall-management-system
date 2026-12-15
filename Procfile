web: python manage.py migrate --noinput && gunicorn goodbuy.wsgi --bind 0.0.0.0:${PORT:-8000} --workers 2 --access-logfile -
