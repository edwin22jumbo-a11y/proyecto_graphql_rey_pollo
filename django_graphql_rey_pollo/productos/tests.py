import json

from django.test import TestCase

from productos.models import Producto


class ReyPolloApiTests(TestCase):
    def _gql(self, query: str, variables: dict | None = None, **extra):
        payload = {'query': query}
        if variables is not None:
            payload['variables'] = variables
        return self.client.post(
            '/graphql/',
            data=json.dumps(payload),
            content_type='application/json',
            **extra,
        )

    def test_productos_iniciales_cargados(self):
        nombres = list(Producto.objects.values_list('nombre', flat=True))
        self.assertEqual(nombres, ['Pollo entero', 'Papas fritas', 'Gaseosa'])

    def test_graphiql_disponible(self):
        resp = self.client.get('/graphql/', HTTP_ACCEPT='text/html')
        self.assertEqual(resp.status_code, 200)
        self.assertIn('GraphiQL', resp.content.decode('utf-8'))

    def test_cors_header_desde_xampp(self):
        resp = self._gql('query { mensaje }', HTTP_ORIGIN='http://localhost')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.headers.get('Access-Control-Allow-Origin'), 'http://localhost')

    def test_graphql_crud_completo(self):
        # 1. Query mensaje + productos
        r = self._gql(
            'query { mensaje productos { id nombre precio descripcion disponible } }'
        )
        self.assertEqual(r.status_code, 200)
        body = r.json()
        self.assertNotIn('errors', body)
        self.assertIn('Rey Pollo', body['data']['mensaje'])
        self.assertEqual(len(body['data']['productos']), 3)

        # 2. Query producto(id) existente y no existente
        primer_id = body['data']['productos'][0]['id']
        r_uno = self._gql(
            'query($id: ID!) { producto(id: $id) { id nombre precio } }',
            {'id': primer_id},
        )
        self.assertEqual(r_uno.json()['data']['producto']['nombre'], 'Pollo entero')

        r_nulo = self._gql(
            'query { producto(id: "99999") { id nombre } }'
        )
        self.assertIsNone(r_nulo.json()['data']['producto'])

        # 3. Mutation agregarProducto
        r_add = self._gql(
            """
            mutation {
              agregarProducto(
                nombre: "Combo familiar"
                precio: 22.5
                descripcion: "Pollo, papas y bebida"
                disponible: true
              ) {
                id
                nombre
                precio
                descripcion
                disponible
              }
            }
            """
        )
        add_body = r_add.json()
        self.assertNotIn('errors', add_body)
        nuevo = add_body['data']['agregarProducto']
        self.assertEqual(nuevo['nombre'], 'Combo familiar')
        self.assertEqual(nuevo['precio'], 22.5)

        # 4. Mutation actualizarProducto
        r_upd = self._gql(
            """
            mutation($id: ID!) {
              actualizarProducto(
                id: $id
                nombre: "Combo super familiar"
                precio: 25.0
                disponible: false
              ) {
                id
                nombre
                precio
                disponible
              }
            }
            """,
            {'id': nuevo['id']},
        )
        upd_body = r_upd.json()
        self.assertNotIn('errors', upd_body)
        actualizado = upd_body['data']['actualizarProducto']
        self.assertEqual(actualizado['nombre'], 'Combo super familiar')
        self.assertEqual(actualizado['precio'], 25.0)
        self.assertFalse(actualizado['disponible'])

        # 5. Mutation eliminarProducto
        r_del = self._gql(
            'mutation($id: ID!) { eliminarProducto(id: $id) }',
            {'id': nuevo['id']},
        )
        self.assertTrue(r_del.json()['data']['eliminarProducto'])

        r_del_again = self._gql(
            'mutation($id: ID!) { eliminarProducto(id: $id) }',
            {'id': nuevo['id']},
        )
        self.assertFalse(r_del_again.json()['data']['eliminarProducto'])

    def test_rest_api_productos(self):
        # GET lista
        r_list = self.client.get('/api/productos/')
        self.assertEqual(r_list.status_code, 200)
        self.assertEqual(len(r_list.json()), 3)

        # POST crear
        r_create = self.client.post(
            '/api/productos/',
            data=json.dumps({
                'nombre': 'Alitas BBQ',
                'precio': 7.50,
                'descripcion': 'Porción de 6 alitas',
                'disponible': True,
            }),
            content_type='application/json',
        )
        self.assertEqual(r_create.status_code, 201)
        creado_id = r_create.json()['id']

        # PATCH actualizar
        r_patch = self.client.patch(
            f'/api/productos/{creado_id}/',
            data=json.dumps({'precio': 8.25, 'disponible': False}),
            content_type='application/json',
        )
        self.assertEqual(r_patch.status_code, 200)
        self.assertEqual(r_patch.json()['precio'], 8.25)

        # DELETE eliminar
        r_delete = self.client.delete(f'/api/productos/{creado_id}/')
        self.assertEqual(r_delete.status_code, 204)
