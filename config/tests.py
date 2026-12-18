"""Smoke tests for the checked-in API documentation."""
from django.test import SimpleTestCase
from django.urls import reverse


class ApiDocumentationTests(SimpleTestCase):
    def test_schema_is_public_and_contains_core_paths(self):
        response = self.client.get(reverse("api-schema"))
        self.assertEqual(response.status_code, 200)
        schema = response.json()
        self.assertEqual(schema["openapi"], "3.0.3")
        self.assertIn("bearerAuth", schema["components"]["securitySchemes"])
        for path in (
            "/api/auth/register/",
            "/api/auth/login/",
            "/api/auth/token/refresh/",
            "/api/auth/me/",
            "/api/patients/",
            "/api/patients/{id}/",
            "/api/doctors/",
            "/api/doctors/{id}/",
            "/api/mappings/",
            "/api/mappings/{id}/",
        ):
            self.assertIn(path, schema["paths"])
        self.assertIn("get", schema["paths"]["/api/mappings/{id}/"])
        self.assertIn("delete", schema["paths"]["/api/mappings/{id}/"])

    def test_swagger_ui_uses_local_schema(self):
        response = self.client.get(reverse("api-docs"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "/api/schema/")
        self.assertContains(response, "SwaggerUIBundle")
