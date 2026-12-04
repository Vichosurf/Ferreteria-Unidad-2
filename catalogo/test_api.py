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


class CatalogoAPICRUDTests(APITestCase):
    def setUp(self):
        self.producto = Producto.objects.create(
            nombre='Martillo CRUD',
            categoria='Herramientas manuales',
            precio=5990,
            stock=12,
        )
        self.url_listado = reverse('api:producto-list')
        self.url_detalle = reverse('api:producto-detail', args=[self.producto.pk])

    def test_post_crea_producto_y_responde_201(self):
        respuesta = self.client.post(
            self.url_listado,
            {
                'nombre': 'Taladro API',
                'categoria': 'Herramientas eléctricas',
                'precio': 49990,
                'stock': 8,
            },
            format='json',
        )

        self.assertEqual(respuesta.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Producto.objects.filter(nombre='Taladro API').exists())

    def test_post_rechaza_datos_invalidos_con_400(self):
        respuesta = self.client.post(
            self.url_listado,
            {
                'nombre': 'Producto inválido',
                'categoria': 'Categoría inexistente',
                'precio': 500,
                'stock': 80,
            },
            format='json',
        )

        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('categoria', respuesta.data)
        self.assertIn('precio', respuesta.data)
        self.assertIn('stock', respuesta.data)

    def test_put_actualiza_producto_y_responde_200(self):
        respuesta = self.client.put(
            self.url_detalle,
            {
                'nombre': 'Martillo actualizado',
                'categoria': 'Herramientas manuales',
                'precio': 7990,
                'stock': 15,
            },
            format='json',
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.nombre, 'Martillo actualizado')
        self.assertEqual(self.producto.precio, 7990)

    def test_patch_actualiza_parcialmente_producto_y_responde_200(self):
        respuesta = self.client.patch(
            self.url_detalle,
            {'stock': 20},
            format='json',
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.stock, 20)

    def test_delete_elimina_producto_y_responde_204(self):
        respuesta = self.client.delete(self.url_detalle)

        self.assertEqual(respuesta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Producto.objects.filter(pk=self.producto.pk).exists())
