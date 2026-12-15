
"""
Rutas principales del proyecto Sistema de Gestión de Butacas.
"""


from django.urls import path, include

from config.views import health_check


urlpatterns = [
    path("api/health/", health_check, name="health-check"),

    path(
        "api/academico/",
        include("academico.urls"),
    ),
]
