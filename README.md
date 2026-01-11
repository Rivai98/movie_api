# Movie Review API

Django + DRF Movie Review API with JWT authentication.

Quick start (local):

1. Create virtualenv and install:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and set `SECRET_KEY`.

3. Run migrations and start server:

```bash
python manage.py migrate
python manage.py runserver
```

API endpoints:
- `POST /api/token/` - obtain JWT
- `POST /api/token/refresh/` - refresh JWT
- `GET /api/reviews/` - list reviews (filter, search, ordering, pagination)
- `POST /api/reviews/` - create review (auth required)
- `GET /api/reviews/?movie_title=Inception` - filter by movie

Deployment: prepared for Heroku (Procfile). Use `dj-database-url` and `DATABASE_URL` for production Postgres.
