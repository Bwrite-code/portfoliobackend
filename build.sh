#!/usr/bin/env bash
# exit on error
set -o errexit

echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

echo "⚡ Running Django migrations..."
python manage.py migrate
# Automatically create a superuser if it doesn’t already exist
python manage.py createsuperuser \
  --noinput \
  --username $DJANGO_SUPERUSER_USERNAME \
  --email $DJANGO_SUPERUSER_EMAIL || true
echo "⚡ Collecting static files..."
python manage.py collectstatic --no-input

echo "✅ Backend deployed successfully!"
