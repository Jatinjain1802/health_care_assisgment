# Healthcare REST API reference

Base URL: `http://127.0.0.1:8000`

Try requests through [Swagger UI](http://127.0.0.1:8000/api/docs/), use the [OpenAPI specification](openapi.json), or import the [Postman collection](../postman/Healthcare_API.postman_collection.json).

## Authentication

Register a test account:

```http
POST /api/auth/register/
Content-Type: application/json
```

```json
{"name":"Demo Reviewer","email":"reviewer@example.com","password":"DemoStrong!92"}
```

Returns HTTP 201 with `success`, `message`, `user` and `tokens.access` / `tokens.refresh`.

Login with `{"email":"reviewer@example.com","password":"DemoStrong!92"}` to `POST /api/auth/login/`. A successful HTTP 200 contains top-level `access`, `refresh` and `user`. This response differs from the registration response.

Use `Authorization: Bearer <access_token>` for protected operations. Refresh using `POST /api/auth/token/refresh/` with `{"refresh":"<refresh_token>"}`; the response contains a new `access` token.

| Method | Path | Success |
| --- | --- | --- |
| POST | /api/auth/register/ | 201 |
| POST | /api/auth/login/ | 200 |
| POST | /api/auth/token/refresh/ | 200 |
| GET | /api/auth/me/ | 200 |

## Patients

Patient records are visible only to their creators. Creating a record sets the creator from the authenticated user, not from the request body.

| Method | Path | Success |
| --- | --- | --- |
| GET | /api/patients/ | 200 |
| POST | /api/patients/ | 201 |
| GET | /api/patients/{id}/ | 200 |
| PUT | /api/patients/{id}/ | 200 |
| PATCH | /api/patients/{id}/ | 200 |
| DELETE | /api/patients/{id}/ | 204 |

Example create or full update:

```json
{
  "name": "Demo Patient",
  "age": 32,
  "gender": "O",
  "email": "patient@example.com",
  "phone": "+919876543210",
  "address": "Example address",
  "medical_history": "Synthetic example only"
}
```

Required: name (minimum 2 characters), age (0–150), gender (M, F or O). Optional: email, phone, address and medical_history. PATCH accepts partial fields, e.g. `{"age":33}`. The returned record includes id, creator email and timestamps. A record owned by another user returns 404.

## Doctors

All authenticated users may read doctor records. Only a doctor record's creator can edit or delete it. A different creator receives 403.

| Method | Path | Success |
| --- | --- | --- |
| GET | /api/doctors/ | 200 |
| POST | /api/doctors/ | 201 |
| GET | /api/doctors/{id}/ | 200 |
| PUT | /api/doctors/{id}/ | 200 |
| PATCH | /api/doctors/{id}/ | 200 |
| DELETE | /api/doctors/{id}/ | 204 |

Example create or full update:

```json
{
  "name": "Demo Doctor",
  "specialization": "Cardiology",
  "email": "doctor@example.com",
  "phone": "+919876543211",
  "experience_years": 8,
  "hospital": "Example Hospital"
}
```

Required: name, specialization, unique email. Optional: phone, experience_years (0–70; defaults to 0) and hospital. The API normalizes specialization and email. Filter list results with `GET /api/doctors/?specialization=cardiology`. PATCH accepts partial updates.

## Patient–doctor mappings

Create a patient and doctor first, then substitute their actual numeric IDs.

```json
{"patient":1,"doctor":2,"notes":"Demo assignment"}
```

| Method | Path | Success |
| --- | --- | --- |
| GET | /api/mappings/ | 200 |
| POST | /api/mappings/ | 201 |
| GET | /api/mappings/{patient_id}/ | 200 |
| DELETE | /api/mappings/{mapping_id}/ | 200 |

The POST response includes the mapping's own `id`, patient and doctor IDs, readable names, specialization, notes and creation timestamp. Keep the mapping ID for DELETE.

- GET by patient ID returns `patient_id`, `patient_name`, `doctor_count` and `doctors` (nested doctor records, mapping ID, notes, assigned timestamp).
- DELETE by mapping ID removes only that assignment and returns `success` and `message`.
- Assignments are restricted to patients owned by the current user. A nonexistent or unowned patient ID in POST is rejected with 400; a nonexistent or unowned detail or mapping ID returns 404. Duplicate assignments return 400.

## Pagination and errors

Patient, doctor and mapping list endpoints use `?page=1` and return a JSON object containing `count`, `next`, `previous` and `results`.

Example validation error (400):

```json
{
  "success": false,
  "status_code": 400,
  "message": "Validation failed.",
  "errors": {"age":["Ensure this value is less than or equal to 150."]}
}
```

| Status | Meaning |
| --- | --- |
| 200 | Successful login, read, update, refresh or mapping deletion |
| 201 | Created |
| 204 | Successful patient or doctor deletion (empty body) |
| 400 | Invalid input, duplicate or integrity error |
| 401 | Missing, invalid or expired credentials |
| 403 | Operation not permitted |
| 404 | Missing resource or patient not owned by requester |
| 405 | Unsupported method |
| 500 | Unexpected server error |

Examples use fictional data. Actual validation messages can vary with input and installed package versions.
