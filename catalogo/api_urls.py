from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .api_views import ProductoViewSet

app_name = 'api'

router = DefaultRouter()
router.register('productos', ProductoViewSet, basename='producto')

urlpatterns = [
    path('', include(router.urls)),
]
