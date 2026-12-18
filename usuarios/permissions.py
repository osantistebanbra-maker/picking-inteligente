from rest_framework.permissions import BasePermission


class EsAdministrador(BasePermission):

    def has_permission(self, request, view):
        usuario = request.user

        return bool(
            usuario.is_authenticated and
            (usuario.is_superuser or usuario.rol == "ADMIN")
        )


class EsSupervisor(BasePermission):

    def has_permission(self, request, view):
        usuario = request.user

        return bool(
            usuario.is_authenticated and
            usuario.rol == "SUPERVISOR"
        )


class EsOperario(BasePermission):

    def has_permission(self, request, view):
        usuario = request.user

        return bool(
            usuario.is_authenticated and
            usuario.rol == "OPERARIO"
        )


class EsAdministradorOSupervisor(BasePermission):

    def has_permission(self, request, view):
        usuario = request.user

        return bool(
            usuario.is_authenticated and
            (
                usuario.is_superuser or
                usuario.rol in ["ADMIN", "SUPERVISOR"]
            )
        )