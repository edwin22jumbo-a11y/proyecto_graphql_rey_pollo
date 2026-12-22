from rest_framework import serializers

from productos.models import Producto


class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'precio', 'descripcion', 'disponible']

    def validate_precio(self, value: float) -> float:
        if value < 0:
            raise serializers.ValidationError('El precio no puede ser negativo.')
        return value
