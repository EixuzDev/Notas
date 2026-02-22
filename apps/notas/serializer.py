from rest_framework import serializers
from .models import Nota

class NotaSerializer(serializers.ModelSerializer):
    contenido = serializers.CharField(write_only=True, required=False)
    class Meta:
        model = Nota
        fields = '__all__'
