from django.contrib import admin
from django.utils.html import format_html

from .models import CategoriaMenu, InfoRestaurante, Plato


@admin.register(InfoRestaurante)
class InfoRestauranteAdmin(admin.ModelAdmin):
    list_display = (
        "nombre_fantasia",
        "telefono_reservas",
        "horario_atencion",
        "abierto_ahora",
    )
    list_filter = ("abierto_ahora",)
    search_fields = ("nombre_fantasia", "direccion", "telefono_reservas")


@admin.register(CategoriaMenu)
class CategoriaMenuAdmin(admin.ModelAdmin):
    list_display = ("nombre", "icono", "orden", "activa")
    list_filter = ("activa",)
    search_fields = ("nombre",)
    ordering = ("orden", "nombre")


@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = (
        "nombre",
        "codigo",
        "categoria",
        "precio",
        "disponible",
        "es_vegano",
    )
    list_filter = ("categoria", "disponible", "es_vegano")
    search_fields = ("codigo", "nombre", "descripcion")
    list_select_related = ("categoria",)
    readonly_fields = ("vista_previa",)

    @admin.display(description="Vista previa de la fotografía")
    def vista_previa(self, obj):
        if obj and obj.imagen:
            return format_html(
                '<img src="{}" alt="Fotografía del plato" width="240" '
                'style="max-height:180px;object-fit:contain;">',
                obj.imagen.url,
            )
        return "Sin fotografía"
