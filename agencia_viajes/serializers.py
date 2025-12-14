from rest_framework import serializers
from .models import Destino, PaqueteTuristico, Reserva

class DestinoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Destino
        fields = '__all__'


class PaqueteTuristicoSerializer(serializers.ModelSerializer):
    destinos = DestinoSerializer(many=True)
    class Meta:
        model = PaqueteTuristico
        fields = '__all__'


class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = '__all__'
