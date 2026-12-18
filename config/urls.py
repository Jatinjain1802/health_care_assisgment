"""Root URL configuration: every API lives under /api/."""
from django.contrib import admin
from django.urls import include, path

from .docs import openapi_schema, swagger_ui

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/schema/", openapi_schema, name="api-schema"),
    path("api/docs/", swagger_ui, name="api-docs"),
    path("api/auth/", include("accounts.urls")),
    path("api/patients/", include("patients.urls")),
    path("api/doctors/", include("doctors.urls")),
    path("api/mappings/", include("mappings.urls")),
]
