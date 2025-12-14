from django.db import models
from django.contrib.auth.models import User

class Destino(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    actividades = models.TextField()
    costo = models.DecimalField(max_digits=10, decimal_places=2)
    usuario_creador = models.ForeignKey(User, related_name='destinos_creados', on_delete=models.SET_NULL, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    usuario_modificador = models.ForeignKey(User, related_name='destinos_modificados', on_delete=models.SET_NULL, null=True, blank=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nombre


class PaqueteTuristico(models.Model):
    destinos = models.ManyToManyField(Destino)
    precio_total = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    usuario_creador = models.ForeignKey(User, related_name='paquetes_creados', on_delete=models.SET_NULL, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    usuario_modificador = models.ForeignKey(User, related_name='paquetes_modificados', on_delete=models.SET_NULL, null=True, blank=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Paquete: {self.fecha_inicio} - {self.fecha_fin}"


class Reserva(models.Model):
    usuario = models.ForeignKey(User, related_name='reservas', on_delete=models.CASCADE)
    paquete_turistico = models.ForeignKey(PaqueteTuristico, related_name='reservas', on_delete=models.CASCADE)
    fecha_reserva = models.DateTimeField(auto_now_add=True)
    cantidad_personas = models.PositiveIntegerField()

    def __str__(self):
        return f"Reserva de {self.usuario.username} para {self.paquete_turistico}"
