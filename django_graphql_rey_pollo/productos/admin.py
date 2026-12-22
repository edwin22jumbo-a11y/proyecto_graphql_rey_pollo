from django.contrib import admin

from productos.models import Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'precio', 'disponible')
    list_filter = ('disponible',)
    search_fields = ('nombre', 'descripcion')
    ordering = ('id',)
