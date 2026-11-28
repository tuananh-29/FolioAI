#!/bin/sh
set -e

echo "⏳ Đang chờ PostgreSQL khởi động tại ${POSTGRES_HOST:-db}:${POSTGRES_PORT:-5432}..."
while ! nc -z "${POSTGRES_HOST:-db}" "${POSTGRES_PORT:-5432}"; do
  sleep 1
done
echo "✅ PostgreSQL đã sẵn sàng!"

echo "🔄 Đang tạo và chạy Migrations..."
python manage.py makemigrations portfolio_app --noinput
python manage.py migrate --noinput

echo "🌱 Đang khởi tạo dữ liệu mẫu (Task 1 -> Task 5)..."
python manage.py seed_data

echo "🚀 Khởi chạy Django Server tại http://localhost:8000 ..."
exec python manage.py runserver 0.0.0.0:8000
