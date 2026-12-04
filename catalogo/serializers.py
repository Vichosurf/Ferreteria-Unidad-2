from rest_framework import serializers

from .models import Producto


class ProductoSerializer(serializers.ModelSerializer):
    """Serializa el catálogo y conserva las validaciones definidas en Producto."""

    class Meta:
        model = Producto
        fields = ('id', 'nombre', 'categoria', 'precio', 'stock')
        read_only_fields = ('id',)

    def validate_nombre(self, value):
        nombre = value.strip()
        if not nombre:
            raise serializers.ValidationError(
                'El nombre del producto no puede estar vacío.'
            )
        return nombre
