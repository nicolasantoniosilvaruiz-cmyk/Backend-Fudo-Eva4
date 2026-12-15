from django.urls import include, path
from rest_framework.routers import SimpleRouter

from .views import CategoriaMenuListView, InfoRestauranteView, PlatoViewSet

app_name = "menu"

router = SimpleRouter()
router.register("platos", PlatoViewSet, basename="plato")

urlpatterns = [
    path("restaurante/", InfoRestauranteView.as_view(), name="restaurante"),
    path("categorias/", CategoriaMenuListView.as_view(), name="categorias"),
    path("", include(router.urls)),
]
