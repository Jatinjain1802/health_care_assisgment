# Healthcare Backend API

A RESTful healthcare management backend built with Django REST Framework, PostgreSQL and JWT authentication. It provides authenticated patient and doctor management, plus many-to-many patient–doctor assignments.

## Features

- Register and log in using email and password; refresh access tokens and view your profile.
- Create, retrieve, update and delete patient records belonging to the signed-in user.
- Browse a shared doctor directory, filter by specialization, and update or delete doctors you created.
- Assign doctors to your patients, view assignments and remove mappings; duplicate mappings are rejected.
- Validate inputs, paginate list responses and return structured API errors.
- Explore the API with Swagger UI or import an executable Postman collection.

## Technology stack

Python, Django, Django REST Framework, Simple JWT, PostgreSQL (psycopg2) and python-dotenv. SQLite is available only as an explicit local-test alternative.

## Quick start

Prerequisites: Python 3.12 (recommended), Git and a running PostgreSQL server.

```bash
git clone https://github.com/Jatinjain1802/health_care_assisgment.git
cd health_care_assisgment
python -m venv .venv
source .venv/bin/activate    # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
cp .env.example .env         # Windows PowerShell: Copy-Item .env.example .env
```

Create the PostgreSQL database and role using the [PostgreSQL setup guide](docs/POSTGRESQL_SETUP.md). Edit `.env` with the actual database credentials and a fresh random `DJANGO_SECRET_KEY`. The sample file contains placeholders, not production credentials. Never commit `.env`.

Generate a development secret if needed:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the generated value into the `DJANGO_SECRET_KEY` entry in `.env`, then run:

```bash
python manage.py migrate
python manage.py check
python manage.py runserver
```

The local server runs at `http://127.0.0.1:8000`.

## API documentation and testing

| Resource | Location |
| --- | --- |
| Interactive Swagger UI | http://127.0.0.1:8000/api/docs/ |
| OpenAPI JSON (served by Django) | http://127.0.0.1:8000/api/schema/ |
| [OpenAPI 3 specification](docs/openapi.json) | Checked-in, importable JSON |
| [API reference](docs/API_REFERENCE.md) | Endpoints, authentication, payloads and statuses |
| [Postman guide](docs/POSTMAN_GUIDE.md) | Import, run and interpret test requests |
| [Postman collection](postman/Healthcare_API.postman_collection.json) | Import directly into Postman |

Swagger UI requires internet access to load its version-pinned frontend assets from a CDN. The OpenAPI JSON and Postman collection can be used without the CDN. Use only synthetic test records and test tokens with the demo UI.

### Main endpoints

All paths end with a trailing slash. Requests use JSON. Except for registration, login, refresh and documentation, API access requires an access token.

| Method | Path | Purpose |
| --- | --- | --- |
| POST | /api/auth/register/ | Register |
| POST | /api/auth/login/ | Log in |
| POST | /api/auth/token/refresh/ | Refresh access token |
| GET | /api/auth/me/ | Current user |
| GET, POST | /api/patients/ | List own patients / create patient |
| GET, PUT, PATCH, DELETE | /api/patients/{id}/ | Retrieve / edit / delete own patient |
| GET, POST | /api/doctors/ | List all doctors / create doctor |
| GET, PUT, PATCH, DELETE | /api/doctors/{id}/ | Retrieve / edit / delete doctor |
| GET, POST | /api/mappings/ | List own patient assignments / assign doctor |
| GET | /api/mappings/{patient_id}/ | Get doctors assigned to a patient |
| DELETE | /api/mappings/{mapping_id}/ | Remove one assignment |

**Mapping IDs:** the detail route deliberately interprets the path ID as a patient ID for GET and a mapping ID for DELETE, as requested by the assignment.

Send the access token returned from login as:

```http
Authorization: Bearer <access_token>
Content-Type: application/json
```

List endpoints return `count`, `next`, `previous` and `results` (20 items per page by default).

## Automated tests

```bash
python manage.py test
```

Run against PostgreSQL for assignment verification; Django needs permission to create its temporary test database. For a quick isolated SQLite run on macOS/Linux: `DB_ENGINE=sqlite3 python manage.py test`. On PowerShell, temporarily set `$env:DB_ENGINE = "sqlite3"` and remove it afterward.

The test suites cover authentication, CRUD, validation, patient ownership, doctor permissions and mapping rules. See the [Postman guide](docs/POSTMAN_GUIDE.md) for an end-to-end manual or Collection Runner workflow. No test results are implied by these instructions; run them in your configured environment.

## Project structure

```text
accounts/     Custom user model, registration, login and JWT endpoints
patients/     Patient models, serializers, views and tests
doctors/      Doctor directory and creator-only write permissions
mappings/     Patient–doctor assignment model, endpoints and tests
core/         Shared permissions, validation, timestamps and error handling
config/       Django configuration, URL routing and documentation views
docs/         Database setup, API reference and OpenAPI schema
postman/      Importable API test collection
templates/    Swagger UI template
```

## Data model

- User → Patient: one-to-many (creator / owner).
- User → Doctor: one-to-many (creator); doctor listing is shared.
- Patient ↔ Doctor: many-to-many through PatientDoctorMapping; a unique constraint prevents duplicate doctor assignments to the same patient.
- User → PatientDoctorMapping: records the user who assigned a doctor.

## Security notes

Passwords are hashed by Django; JWT authentication and ownership checks protect API routes. Secrets are read from environment variables. This repository is an educational backend, not a production clinical system. Before using real patient data, add production deployment hardening, access/audit controls, retention policies, backups and a formal security and privacy review.

## Author

Jatin Jain — [GitHub](https://github.com/Jatinjain1802)
