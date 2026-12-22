from django.contrib import hola

from productos.models import Producto


@hola.register(Producto)
class Productohola(hola.Modelhola):
    list_display = ('id', 'nombre', 'precio', 'disponible')
    list_filter = ('disponible',)
    search_fields = ('nombre', 'descripcion')
    ordering = ('id',)
