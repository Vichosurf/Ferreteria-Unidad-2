from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Producto


class CatalogoAPILecturaTests(APITestCase):
    def setUp(self):
        self.producto = Producto.objects.create(
            nombre='Martillo API',
            categoria='Herramientas manuales',
            precio=5990,
            stock=12,
        )

    def test_listado_responde_json_con_200(self):
        respuesta = self.client.get(
            reverse('api:producto-list'),
            HTTP_ACCEPT='application/json',
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(respuesta['Content-Type'], 'application/json')
        self.assertEqual(respuesta.data[0]['nombre'], self.producto.nombre)

    def test_detalle_existente_responde_200(self):
        respuesta = self.client.get(
            reverse('api:producto-detail', args=[self.producto.pk]),
            HTTP_ACCEPT='application/json',
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(respuesta.data['id'], self.producto.pk)

    def test_detalle_inexistente_responde_404(self):
        respuesta = self.client.get(
            reverse('api:producto-detail', args=[99999]),
            HTTP_ACCEPT='application/json',
        )

        self.assertEqual(respuesta.status_code, status.HTTP_404_NOT_FOUND)
