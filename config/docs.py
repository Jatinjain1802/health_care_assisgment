"""Serve the versioned OpenAPI specification and interactive API documentation."""
import json

from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_safe


@require_safe
def openapi_schema(request):
    """Return the checked-in OpenAPI 3 specification as JSON."""
    with (settings.BASE_DIR / "docs" / "openapi.json").open(encoding="utf-8") as spec:
        return JsonResponse(json.load(spec))


@require_safe
def swagger_ui(request):
    """Render Swagger UI against the same-origin schema."""
    return render(request, "swagger.html")
