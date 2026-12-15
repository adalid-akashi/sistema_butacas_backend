
from rest_framework.routers import DefaultRouter

from .views import (
    PersonaViewSet,
    GradoAcademicoViewSet,
    ProgramaViewSet,
    PlanificacionProgramaViewSet,
    TituloIntermedioViewSet,
    TituladoViewSet,
)


router = DefaultRouter()

router.register("personas", PersonaViewSet, basename="persona")
router.register("grados-academicos", GradoAcademicoViewSet, basename="grado-academico")
router.register("programas", ProgramaViewSet, basename="programa")
router.register("planificaciones", PlanificacionProgramaViewSet, basename="planificacion")
router.register("titulos-intermedios", TituloIntermedioViewSet, basename="titulo-intermedio")
router.register("titulados", TituladoViewSet, basename="titulado")


urlpatterns = router.urls
