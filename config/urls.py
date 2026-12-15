
"""
Rutas principales del proyecto Sistema de Gestión de Butacas.
"""

from django.urls import path

from config.views import health_check


urlpatterns = [
    path("api/health/", health_check, name="health-check"),
]
