from django.core.management.base import BaseCommand

from productos.models import Producto

PRODUCTOS_INICIALES = [
    {
        'nombre': 'Pollo entero',
        'precio': 18.00,
        'descripcion': 'Pollo asado completo',
        'disponible': True,
    },
    {
        'nombre': 'Papas fritas',
        'precio': 2.50,
        'descripcion': 'Porción de papas fritas',
        'disponible': True,
    },
    {
        'nombre': 'Gaseosa',
        'precio': 1.50,
        'descripcion': 'Bebida personal',
        'disponible': True,
    },
]


class Command(BaseCommand):
    help = 'Carga los 3 productos iniciales de ejemplo para Restaurante Rey Pollo.'

    def handle(self, *args, **options):
        creados = 0
        for item in PRODUCTOS_INICIALES:
            _, created = Producto.objects.get_or_create(
                nombre=item['nombre'],
                defaults={
                    'precio': item['precio'],
                    'descripcion': item['descripcion'],
                    'disponible': item['disponible'],
                },
            )
            if created:
                creados += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Carga inicial completada: {creados} producto(s) creado(s), '
                f'{Producto.objects.count()} en total.'
            )
        )
