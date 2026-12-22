from django.db import models


class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    precio = models.FloatField()
    descripcion = models.TextField(blank=True, default='')
    disponible = models.BooleanField(default=True)

    class Meta:
        ordering = ['id']
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'

    def __str__(self) -> str:
        return f'{self.nombre} (${self.precio:.2f})'
