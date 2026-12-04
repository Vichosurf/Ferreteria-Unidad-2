from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Compra, Producto


class CatalogoAPILecturaTests(APITestCase):
    def setUp(self):
        self.producto = Producto.objects.create(
            nombre='Martillo API',
            categoria='Herramientas manuales',
            precio=5990,
            stock=12,
        )

    def test_listado_publico_responde_json_con_200(self):
        respuesta = self.client.get(
            reverse('api:producto-list'),
            HTTP_ACCEPT='application/json',
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(respuesta['Content-Type'], 'application/json')
        self.assertEqual(respuesta.data[0]['nombre'], self.producto.nombre)

    def test_detalle_existente_publico_responde_200(self):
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


class CatalogoAPIJWTTests(APITestCase):
    def setUp(self):
        user_model = get_user_model()
        self.usuario = user_model.objects.create_user(
            username='usuario_api',
            password='ClaveApiSegura-2026',
        )
        self.producto = Producto.objects.create(
            nombre='Martillo CRUD',
            categoria='Herramientas manuales',
            precio=5990,
            stock=12,
        )
        self.url_listado = reverse('api:producto-list')
        self.url_detalle = reverse('api:producto-detail', args=[self.producto.pk])

    def obtener_tokens(self):
        respuesta = self.client.post(
            reverse('token_obtain_pair'),
            {
                'username': 'usuario_api',
                'password': 'ClaveApiSegura-2026',
            },
            format='json',
        )
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertIn('access', respuesta.data)
        self.assertIn('refresh', respuesta.data)
        return respuesta.data

    def autenticar(self):
        tokens = self.obtener_tokens()
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {tokens['access']}"
        )
        return tokens

    def test_endpoint_obtiene_token_access_y_refresh(self):
        tokens = self.obtener_tokens()
        self.assertTrue(tokens['access'])
        self.assertTrue(tokens['refresh'])

    def test_credenciales_incorrectas_no_entregan_token(self):
        respuesta = self.client.post(
            reverse('token_obtain_pair'),
            {
                'username': 'usuario_api',
                'password': 'clave_incorrecta',
            },
            format='json',
        )
        self.assertEqual(
            respuesta.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )

    def test_refresh_entrega_nuevos_tokens_y_revoca_el_anterior(self):
        tokens = self.obtener_tokens()
        respuesta = self.client.post(
            reverse('token_refresh'),
            {'refresh': tokens['refresh']},
            format='json',
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertIn('access', respuesta.data)
        self.assertIn('refresh', respuesta.data)
        self.assertNotEqual(respuesta.data['refresh'], tokens['refresh'])

        respuesta_token_anterior = self.client.post(
            reverse('token_refresh'),
            {'refresh': tokens['refresh']},
            format='json',
        )
        self.assertEqual(
            respuesta_token_anterior.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )

    def test_post_crea_producto_con_jwt_y_responde_201(self):
        self.autenticar()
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
        self.autenticar()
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

    def test_post_rechaza_nombre_en_blanco_con_400(self):
        self.autenticar()
        respuesta = self.client.post(
            self.url_listado,
            {
                'nombre': '   ',
                'categoria': 'Herramientas manuales',
                'precio': 5990,
                'stock': 5,
            },
            format='json',
        )
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('nombre', respuesta.data)

    def test_put_actualiza_producto_con_jwt_y_responde_200(self):
        self.autenticar()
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

    def test_patch_actualiza_parcialmente_producto_con_jwt(self):
        self.autenticar()
        respuesta = self.client.patch(
            self.url_detalle,
            {'stock': 20},
            format='json',
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.stock, 20)

    def test_delete_elimina_producto_con_jwt_y_responde_204(self):
        self.autenticar()
        respuesta = self.client.delete(self.url_detalle)

        self.assertEqual(respuesta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Producto.objects.filter(pk=self.producto.pk).exists())

    def test_delete_producto_con_compras_responde_409_sin_error_500(self):
        Compra.objects.create(
            usuario=self.usuario,
            producto=self.producto,
            nombre_producto=self.producto.nombre,
            precio_unitario=self.producto.precio,
            cantidad=1,
        )
        self.autenticar()

        respuesta = self.client.delete(self.url_detalle)

        self.assertEqual(respuesta.status_code, status.HTTP_409_CONFLICT)
        self.assertIn('detail', respuesta.data)
        self.assertTrue(Producto.objects.filter(pk=self.producto.pk).exists())

    def test_escrituras_sin_token_responden_401(self):
        self.client.credentials()
        datos = {
            'nombre': 'Producto protegido',
            'categoria': 'Herramientas manuales',
            'precio': 9990,
            'stock': 3,
        }

        respuestas = [
            self.client.post(self.url_listado, datos, format='json'),
            self.client.put(self.url_detalle, datos, format='json'),
            self.client.patch(self.url_detalle, {'stock': 4}, format='json'),
            self.client.delete(self.url_detalle),
        ]

        for respuesta in respuestas:
            self.assertEqual(
                respuesta.status_code,
                status.HTTP_401_UNAUTHORIZED,
            )

        self.producto.refresh_from_db()
        self.assertEqual(self.producto.nombre, 'Martillo CRUD')
        self.assertEqual(self.producto.stock, 12)
