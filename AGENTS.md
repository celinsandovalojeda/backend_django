# AGENTS.md

Django 6.1.3 + Django REST Framework 3.18.3 demo API (single app, SQLite). No CI, lint, formatter, typecheck, or requirements file.

## Commands (Windows PowerShell)

Run everything with the checked-in venv; activating is unnecessary:

```powershell
.\env\Scripts\python.exe manage.py check
.\env\Scripts\python.exe manage.py migrate
.\env\Scripts\python.exe manage.py runserver
.\env\Scripts\python.exe manage.py test api
.\env\Scripts\python.exe manage.py shell -c "..."
```

- Django settings module: `drf.settings` (set in `manage.py`). `drf/` is the project package — not the DRF library.
- Dependencies exist only inside `env/` (gitignored, Python 3.14.7). There is no `requirements.txt`/`pyproject.toml`; if rebuilding, install `Django==6.1.3` and `djangorestframework==3.18.3`. Do not delete `env/`.

## Routing, auth, and templates

- `drf/urls.py` mounts `/admin/`, `/api/` → `api.urls`, and `/api/token/` + `/api/token/refresh/`. `CustomTokenObtainPairView` lives in `api/serializer.py` — import it from `api.serializer`, not from `rest_framework_simplejwt.views`.
- `api/urls.py` is included under `/api/`, so its own paths must not repeat the `api/` prefix: use `path('', include(router.urls))` for `/api/programmers/`.
- `REST_FRAMEWORK` defaults to JWT + `IsAuthenticated`; `ProgrammerViewSet` overrides with `AllowAny`.
- `index_view` (`api/views.py`) renders `templates/api/programmers.html` at `/api/`. Templates live in the root `templates/` dir and are found via `TEMPLATES[0]['DIRS']`; there is no `/` route (root returns 404).
- DB is `db.sqlite3` at repo root. Model changes require `makemigrations api` + `migrate`; commit the new migration.

## Layout

- `api/` — the only app: `models.py` (single model `programmer`), `serializer.py`, `views.py` (`ProgrammerViewSet`, `ProtectedResourceView`, `index_view`), `urls.py`, `migrations/`.
- `drf/` — settings, root URLconf, WSGI/ASGI.
- `templates/` — `base.html` and `api/programmers.html` (JS fetches `/api/programmers/`).

## Conventions to match

- Serializer module is singular `api/serializer.py` — not `serializers.py`.
- Model class is lowercase `programmer`, and field `is_activate` (not `is_active`) is part of the existing migration; rename only with a migration.
- Source comments are in Spanish; keep new comments consistent.
- `api/tests.py` is empty — no test patterns to follow yet.

## Git

Only `README.md` is tracked; `api/`, `drf/`, `manage.py`, and `db.sqlite3` are untracked. Check `git status` before bulk adds and never commit `env/` or `db.sqlite3`.
