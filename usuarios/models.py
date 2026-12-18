from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models


class UsuarioManager(UserManager):

    def create_superuser(self, username, email=None,
                         password=None, **extra_fields):

        extra_fields["rol"] = "ADMIN"

        return super().create_superuser(
            username, email, password, **extra_fields
        )


class Usuario(AbstractUser):

    class Rol(models.TextChoices):
        ADMIN = "ADMIN", "Administrador"
        SUPERVISOR = "SUPERVISOR", "Supervisor"
        OPERARIO = "OPERARIO", "Operario"

    rol = models.CharField(
        max_length=15,
        choices=Rol.choices,
        default=Rol.OPERARIO
    )

    objects = UsuarioManager()

    def __str__(self):
        return f"{self.username} - {self.get_rol_display()}"