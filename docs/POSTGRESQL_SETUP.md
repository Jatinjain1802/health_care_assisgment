# PostgreSQL setup

PostgreSQL is the default backend. SQLite remains available for optional local tests by setting `DB_ENGINE=sqlite3` explicitly.

## 1. Prepare the database

Install PostgreSQL and start its service. Open psql as a PostgreSQL administrator (for example, `psql -U postgres` on a typical installation or `sudo -u postgres psql` on Linux). In psql, run:

```sql
CREATE ROLE healthcare_user LOGIN;
\password healthcare_user
CREATE DATABASE healthcare_db OWNER healthcare_user;
```

When prompted by `\password`, choose a strong unique password. These commands are for a new development database; if the role or database already exists, reuse it after checking ownership and credentials rather than recreating it.

For local Django test database creation only, an administrator may grant:

```sql
ALTER ROLE healthcare_user CREATEDB;
```

This is optional for running tests. Prefer a separate local test role or environment; do not give a production application role database-creation privileges.

Exit psql with `\q`.

## 2. Configure environment variables

Copy `.env.example` to `.env` (from the project root), then edit it:

```dotenv
DJANGO_SECRET_KEY=<new-random-secret>
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

DB_ENGINE=postgresql
DB_NAME=healthcare_db
DB_USER=healthcare_user
DB_PASSWORD=<the-password-you-set>
DB_HOST=localhost
DB_PORT=5432

JWT_ACCESS_MINUTES=60
JWT_REFRESH_DAYS=1
```

Replace placeholder values. Generate a secret using `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` after installing dependencies. Optional `JWT_SIGNING_KEY` can be set to a separate secret.

Do not commit `.env`. Set `DJANGO_DEBUG=False` in deployed environments.

## 3. Verify the database and migrate

Activate your Python virtual environment, install the requirements, then:

```bash
python -m pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py showmigrations
python manage.py shell -c "from django.db import connection; connection.ensure_connection(); print(connection.vendor); print(connection.settings_dict['NAME'])"
```

The final command should print `postgresql` and `healthcare_db` (or your selected database name). It does not print the password.

Optional: `python manage.py createsuperuser` for Django admin.

## 4. Run and test

```bash
python manage.py runserver
python manage.py test
```

Run tests on a local PostgreSQL instance and ensure the selected test role may create the temporary test database. Tests should not target a production database. Open Swagger UI at http://127.0.0.1:8000/api/docs/ or use the [Postman collection](../postman/Healthcare_API.postman_collection.json).

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Connection refused | PostgreSQL is running, host and port are correct. |
| Password authentication failed | Role exists and `DB_USER` and `DB_PASSWORD` match its credentials. |
| Database does not exist | Create the database and assign it to the development role. |
| Permission denied during tests | Use a development test role with the required temporary database permissions. |
| Unexpected SQLite database | Verify `DB_ENGINE=postgresql` and check for shell environment overrides. |

Existing SQLite records are not transferred automatically. Back up any existing data and use a deliberate migration process if you need to preserve it.
