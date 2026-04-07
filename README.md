# MTD Social (Instagram + TikTok clone)

Full-stack social network with Django + DRF + Channels + Celery backend and React + Redux + Tailwind frontend.

## Stack
- Backend: Django 4.2+ (compatible), DRF, JWT, Channels, Celery, PostgreSQL, Redis.
- Frontend: React (Vite), Redux Toolkit, Axios, TailwindCSS.
- Push: Firebase Cloud Messaging.
- Media: Local storage in dev, optional S3/MinIO.

## Project structure
- `django_backend/` — API, authentication, posts, stories, chats, notifications.
- `react_frontend/` — client app with pages, slices, services.
- `docker-compose.yml` — PostgreSQL + Redis + MinIO for local dev.

## Run guide
1. Clone repository.
2. Run infrastructure:
   ```bash
   docker-compose up -d
   ```
3. Backend setup:
   ```bash
   cd django_backend
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
4. Channels worker / ASGI process (new terminal):
   ```bash
   cd django_backend
   source .venv/bin/activate
   daphne -b 0.0.0.0 -p 8000 config.asgi:application
   ```
5. Celery worker and beat (new terminal):
   ```bash
   cd django_backend
   source .venv/bin/activate
   celery -A config worker -l info
   celery -A config beat -l info
   ```
6. Frontend setup:
   ```bash
   cd react_frontend
   cp .env.example .env
   npm install
   npm start
   ```

## Security notes
- JWT auth with refresh rotation.
- CORS + CSRF middleware enabled.
- Upload size limits configured in settings.
- File type validation should be extended in serializers before production.

## Firebase Cloud Messaging setup
1. Create project in Firebase Console.
2. Enable Cloud Messaging and generate Web Push certificate key.
3. Fill frontend `.env` values for Firebase SDK.
4. Add `FCM_SERVER_KEY` to `django_backend/.env`.
5. Register device token via `POST /api/v1/notifications/devices/`.

## Production notes
- Serve Django via Gunicorn/Daphne behind Nginx.
- Move static files to CDN.
- Use S3-compatible storage by setting AWS variables.
- Add HTTPS and secure cookie/JWT strategy for production.
