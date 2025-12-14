from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from decimal import Decimal

class Destino(models.Model):
    nombre = models.CharField(max_length=200, unique=True)
    descripcion = models.TextField()
    actividades_disponibles = models.TextField()
    costo = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    usuario_creacion = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='destinos_creados')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    usuario_modificacion = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='destinos_modificados')
    fecha_modificacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Destino'
        verbose_name_plural = 'Destinos'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return self.nombre

class PaqueteTuristico(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    destinos = models.ManyToManyField(Destino, related_name='paquetes')
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    precio_total = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    disponible = models.BooleanField(default=True)
    usuario_creacion = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='paquetes_creados')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Paquete Turístico'
        verbose_name_plural = 'Paquetes Turísticos'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"{self.nombre} ({self.fecha_inicio} - {self.fecha_fin})"

class Reserva(models.Model):
    ESTADO_CHOICES = [('PENDIENTE', 'Pendiente'), ('CONFIRMADA', 'Confirmada'), ('CANCELADA', 'Cancelada')]
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservas')
    paquete = models.ForeignKey(PaqueteTuristico, on_delete=models.CASCADE, related_name='reservas')
    fecha_reserva = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='PENDIENTE')
    numero_personas = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    comentarios = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = 'Reserva'
        verbose_name_plural = 'Reservas'
        ordering = ['-fecha_reserva']

    def __str__(self):
        return f"Reserva #{self.id} - {self.usuario.username} - {self.paquete.nombre}"
