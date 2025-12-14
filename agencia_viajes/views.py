from rest_framework import viewsets
from .models import Destino, PaqueteTuristico, Reserva
from .serializers import DestinoSerializer, PaqueteTuristicoSerializer, ReservaSerializer
from rest_framework.permissions import IsAuthenticated

class DestinoViewSet(viewsets.ModelViewSet):
    queryset = Destino.objects.all()
    serializer_class = DestinoSerializer
    permission_classes = [IsAuthenticated]

class PaqueteTuristicoViewSet(viewsets.ModelViewSet):
    queryset = PaqueteTuristico.objects.all()
    serializer_class = PaqueteTuristicoSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(usuario_creador=self.request.user)

class ReservaViewSet(viewsets.ModelViewSet):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)
