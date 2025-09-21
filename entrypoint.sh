#!/bin/sh
set -e

echo "Applying database migrations..."
python manage.py migrate

echo "Collecting static files..."
python manage.py collectstatic --noinput

echo "Creating superuser if it does not exist..."
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='manohar112').exists():
    User.objects.create_superuser('manohar112', 'lakshmimanohart@gmail.com', 'reddy112')
"

echo "Starting Gunicorn server..."
exec gunicorn heart_attack_proj.wsgi:application --bind 0.0.0.0:8000
