from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet

from .models import Producto
from .serializers import ProductoSerializer


class ProductoViewSet(ModelViewSet):
    """Expone operaciones CRUD para el recurso Producto."""

    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = (AllowAny,)
