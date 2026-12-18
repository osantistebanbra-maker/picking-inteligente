from django.test import TestCase
from rest_framework.test import APITestCase
from .models import Usuario


class UsuarioTest(TestCase):

    def test_crear_operario(self):
        usuario = Usuario.objects.create_user(
            username="operario_test",
            password="ClavePrueba2026!"
        )

        self.assertEqual(usuario.rol, "OPERARIO")
        self.assertTrue(usuario.check_password("ClavePrueba2026!"))

    def test_crear_administrador(self):
        usuario = Usuario.objects.create_superuser(
            username="admin_test",
            password="ClavePrueba2026!"
        )

        self.assertEqual(usuario.rol, "ADMIN")
        self.assertTrue(usuario.is_superuser)


class AutenticacionTest(APITestCase):

    @classmethod
    def setUpTestData(cls):

        cls.admin = Usuario.objects.create_superuser(
            username="administrador",
            password="ClavePrueba2026!"
        )

        cls.operario = Usuario.objects.create_user(
            username="operario",
            password="ClavePrueba2026!",
            rol="OPERARIO"
        )

        cls.supervisor = Usuario.objects.create_user(
            username="supervisor",
            password="ClavePrueba2026!",
            rol="SUPERVISOR"
        )

    def test_obtener_token(self):

        respuesta = self.client.post("/api/token/", {
            "username": "operario",
            "password": "ClavePrueba2026!"
        })

        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("access", respuesta.data)
        self.assertIn("refresh", respuesta.data)

    def test_acceso_sin_autenticacion(self):

        respuesta = self.client.get("/api/usuarios/me/")

        self.assertEqual(respuesta.status_code, 401)

    def test_consultar_usuario_actual(self):

        self.client.force_authenticate(user=self.operario)

        respuesta = self.client.get("/api/usuarios/me/")

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.data["rol"], "OPERARIO")

    def test_administrador_lista_usuarios(self):

        self.client.force_authenticate(user=self.admin)

        respuesta = self.client.get("/api/usuarios/")

        self.assertEqual(respuesta.status_code, 200)

    def test_operario_sin_permiso(self):

        self.client.force_authenticate(user=self.operario)

        respuesta = self.client.get("/api/usuarios/")

        self.assertEqual(respuesta.status_code, 403)

    def test_supervisor_sin_permiso(self):

        self.client.force_authenticate(user=self.supervisor)

        respuesta = self.client.get("/api/usuarios/")

        self.assertEqual(respuesta.status_code, 403)