from django.db.models.deletion import ProtectedError
from rest_framework import permissions, status
from rest_framework.response import Response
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

    def destroy(self, request, *args, **kwargs):
        """Evita un error 500 si el producto tiene compras asociadas."""
        instance = self.get_object()
        try:
            self.perform_destroy(instance)
        except ProtectedError:
            return Response(
                {
                    "detail": (
                        "No se puede eliminar este producto porque tiene "
                        "compras asociadas."
                    )
                },
                status=status.HTTP_409_CONFLICT,
            )
        return Response(status=status.HTTP_204_NO_CONTENT)
