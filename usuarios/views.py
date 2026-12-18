from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import IsAuthenticated

from .models import Usuario
from .serializers import UsuarioSerializer
from .permissions import EsAdministrador


class UsuarioActualView(RetrieveAPIView):

    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


class UsuarioListaView(ListAPIView):

    queryset = Usuario.objects.all().order_by("id")
    serializer_class = UsuarioSerializer
    permission_classes = [EsAdministrador]

from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def inicio(request):
    return render(request, "usuarios/inicio.html")