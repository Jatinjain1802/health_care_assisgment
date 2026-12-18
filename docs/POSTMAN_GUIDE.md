# Postman API testing guide

## Import and run

1. Set up PostgreSQL following [POSTGRESQL_SETUP.md](POSTGRESQL_SETUP.md), apply migrations, and run `python manage.py runserver`.
2. Download [Healthcare_API.postman_collection.json](../postman/Healthcare_API.postman_collection.json) from GitHub (use the raw/download option). In Postman, select **Import**, then choose the JSON file.
3. Open the imported **Healthcare Backend API** collection. Under Variables, set `base_url` to your API origin (default `http://127.0.0.1:8000`, no trailing slash).
4. Use Collection Runner to run all folders once in order, or execute each request sequentially.
5. Review the test assertions and response status codes. Registration and doctor creation generate fresh fictional emails for repeat runs; scripts store the returned JWTs and record IDs as collection variables.

## Request flow

| Folder | Expected flow |
| --- | --- |
| Authentication | Unauthenticated access check (401); register (201); login, refresh and profile (200) |
| Patients | Create (201); list, detail, full/partial updates (200) |
| Doctors | Create (201); list, filter, detail, full/partial updates (200) |
| Mappings | Assign (201); list and get doctors by patient (200); reject duplicate (400); delete mapping (200) |
| Cleanup | Delete demo doctor and patient (204) |

The cleanup requests remove the demo records, not the registered demo user. Repeat runs use new synthetic email addresses. Use a local test database, not real patient information.

## Collection variables

| Variable | Description |
| --- | --- |
| base_url | Server origin |
| auth_email | Randomly generated test account email |
| demo_password | Example password for the generated test account |
| access_token | Captured automatically from registration/login/refresh |
| refresh_token | Captured automatically from registration/login |
| patient_id | Captured from patient creation |
| doctor_email | Randomly generated test doctor email |
| doctor_id | Captured from doctor creation |
| mapping_id | Captured from mapping creation |

Collection-level Bearer authentication uses `{{access_token}}`. Register, login and refresh use no authorization. The GET mapping URL uses `{{patient_id}}`; DELETE uses `{{mapping_id}}`.

If executing individual requests, first run registration and login (or provide your own valid access token and IDs in the local variables). When a token expires, run Refresh Token or Login again.

The collection includes expected-status tests and checks that relevant IDs and tokens are returned. It is a runnable test workflow, not evidence that the underlying server has already been tested. Clear saved token values before sharing/exporting a modified collection.
