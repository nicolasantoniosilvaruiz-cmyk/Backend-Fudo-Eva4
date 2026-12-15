from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class InfoRestaurante(models.Model):
    nombre_fantasia = models.CharField(max_length=150)
    direccion = models.CharField(max_length=255)
    telefono_reservas = models.CharField(max_length=30)
    horario_atencion = models.CharField(max_length=255)
    logo = models.ImageField(upload_to="logos/")
    abierto_ahora = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre_fantasia


class CategoriaMenu(models.Model):
    nombre = models.CharField(max_length=100)
    icono = models.CharField(max_length=20)
    orden = models.PositiveIntegerField(default=0)
    activa = models.BooleanField(default=True)

    class Meta:
        ordering = ["orden", "nombre"]
        verbose_name = "categoría del menú"
        verbose_name_plural = "categorías del menú"

    def __str__(self):
        return self.nombre


class Plato(models.Model):
    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    imagen = models.ImageField(upload_to="platos/", blank=True)
    disponible = models.BooleanField(default=True)
    es_vegano = models.BooleanField(default=False)
    categoria = models.ForeignKey(
        CategoriaMenu,
        on_delete=models.CASCADE,
        related_name="platos",
    )

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre
