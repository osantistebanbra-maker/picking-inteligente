
from django.contrib import admin
from django.urls import path, include

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)

from usuarios.views import (
    UsuarioActualView,
    UsuarioListaView,
)

from django.contrib.auth.views import LoginView, LogoutView
from usuarios.views import inicio

urlpatterns = [

    path("", inicio, name="inicio"),

    path("login/", LoginView.as_view(
        template_name="usuarios/login.html",
        redirect_authenticated_user=True
    ), name="iniciar_sesion"),

    path("logout/", LogoutView.as_view(),
         name="cerrar_sesion"),

    path("admin/", admin.site.urls),

    path("almacen/", include("almacen.urls")),

    path("api/token/", TokenObtainPairView.as_view()),
    path("api/token/refresh/", TokenRefreshView.as_view()),

    path("api/usuarios/me/", UsuarioActualView.as_view()),
    path("api/usuarios/", UsuarioListaView.as_view()),

    path("api/schema/", SpectacularAPIView.as_view(),
         name="schema"),

    path("api/docs/", SpectacularSwaggerView.as_view(
        url_name="schema"), name="swagger-ui"),
]
