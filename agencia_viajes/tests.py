from django.test import TestCase
from .models import Destino, PaqueteTuristico, Reserva
from django.contrib.auth.models import User

class AgenciaViajesTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.destino = Destino.objects.create(
            nombre="Paris",
            descripcion="Ciudad de la luz",
            actividades="Tour Eiffel, Louvre, etc.",
            costo=1000,
            usuario_creador=self.user
        )
        self.paquete = PaqueteTuristico.objects.create(
            precio_total=1500,
            fecha_inicio="2025-01-01",
            fecha_fin="2025-01-10",
            usuario_creador=self.user
        )
        self.paquete.destinos.add(self.destino)

    def test_destino_creation(self):
        destino = Destino.objects.get(nombre="Paris")
        self.assertEqual(destino.descripcion, "Ciudad de la luz")
        self.assertEqual(destino.actividades, "Tour Eiffel, Louvre, etc.")
        self.assertEqual(destino.costo, 1000)

    def test_paquete_turistico_creation(self):
        paquete = PaqueteTuristico.objects.get(precio_total=1500)
        self.assertEqual(paquete.fecha_inicio, "2025-01-01")
        self.assertEqual(paquete.fecha_fin, "2025-01-10")
        self.assertEqual(paquete.destinos.count(), 1)

    def test_reserva_creation(self):
        reserva = Reserva.objects.create(
            usuario=self.user,
            paquete_turistico=self.paquete,
            cantidad_personas=2
        )
        self.assertEqual(reserva.usuario.username, "testuser")
        self.assertEqual(reserva.paquete_turistico.precio_total, 1500)
        self.assertEqual(reserva.cantidad_personas, 2)
