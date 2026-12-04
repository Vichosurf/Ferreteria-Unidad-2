from rest_framework import permissions
from rest_framework.viewsets import ModelViewSet

from .models import Producto
from .serializers import ProductoSerializer


class ProductoViewSet(ModelViewSet):
    """Lectura pública y operaciones de escritura protegidas por JWT."""

    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            permission_classes = (permissions.AllowAny,)
        else:
            permission_classes = (permissions.IsAuthenticated,)
        return [permission() for permission in permission_classes]
