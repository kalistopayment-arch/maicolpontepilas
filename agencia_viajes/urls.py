from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DestinoViewSet, PaqueteTuristicoViewSet, ReservaViewSet

router = DefaultRouter()
router.register(r'destinos', DestinoViewSet)
router.register(r'paquetes', PaqueteTuristicoViewSet)
router.register(r'reservas', ReservaViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
