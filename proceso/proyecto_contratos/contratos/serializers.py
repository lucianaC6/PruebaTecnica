from rest_framework import serializers
from .models import Contrato

class ContratoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contrato
        fields = '__all__'

    def validate(self, data):
        if data['fecha_fin'] < data['fecha_inicio']:
            raise serializers.ValidationError("La fecha de fin no puede ser anterior a la fecha de inicio.")
        if data['monto'] <= 0:
            raise serializers.ValidationError("El monto debe ser positivo.")
        return data
