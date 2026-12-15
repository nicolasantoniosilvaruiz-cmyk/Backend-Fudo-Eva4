from rest_framework import generics, viewsets
from rest_framework.exceptions import NotFound
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.renderers import JSONRenderer

from .models import CategoriaMenu, InfoRestaurante, Plato
from .serializers import (
    CategoriaMenuSerializer,
    InfoRestauranteSerializer,
    PlatoSerializer,
)


class InfoRestauranteView(generics.RetrieveAPIView):
    queryset = InfoRestaurante.objects.order_by("pk")
    serializer_class = InfoRestauranteSerializer
    permission_classes = [AllowAny]
    renderer_classes = [JSONRenderer]

    def get_object(self):
        restaurante = self.get_queryset().first()
        if restaurante is None:
            raise NotFound("No hay un restaurante registrado.")
        self.check_object_permissions(self.request, restaurante)
        return restaurante


class CategoriaMenuListView(generics.ListAPIView):
    queryset = CategoriaMenu.objects.filter(activa=True).order_by("orden", "pk")
    serializer_class = CategoriaMenuSerializer
    permission_classes = [AllowAny]
    renderer_classes = [JSONRenderer]
    pagination_class = None


class PlatoViewSet(viewsets.ModelViewSet):
    queryset = Plato.objects.select_related("categoria").order_by("nombre", "pk")
    serializer_class = PlatoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    parser_classes = [JSONParser, FormParser, MultiPartParser]
    renderer_classes = [JSONRenderer]
    http_method_names = ["get", "post", "patch", "delete", "head", "options"]
    pagination_class = None
    lookup_value_regex = r"\d+"
