from rest_framework import serializers
from .models import Destino, PaqueteTuristico, Reserva
from django.contrib.auth.models import User

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class DestinoSerializer(serializers.ModelSerializer):
    usuario_creacion = UsuarioSerializer(read_only=True)
    usuario_modificacion = UsuarioSerializer(read_only=True)

    class Meta:
        model = Destino
        fields = '__all__'

class PaqueteTuristicoSerializer(serializers.ModelSerializer):
    destinos = DestinoSerializer(many=True, read_only=True)

    class Meta:
        model = PaqueteTuristico
        fields = '__all__'

class ReservaSerializer(serializers.ModelSerializer):
    paquete = PaqueteTuristicoSerializer(read_only=True)
    usuario = UsuarioSerializer(read_only=True)

    class Meta:
        model = Reserva
        fields = '__all__'
