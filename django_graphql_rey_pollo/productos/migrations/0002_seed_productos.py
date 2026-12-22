from django.db import migrations


def cargar_productos_iniciales(apps, schema_editor):
    Producto = apps.get_model('productos', 'Producto')
    iniciales = [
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
    for item in iniciales:
        Producto.objects.get_or_create(
            nombre=item['nombre'],
            defaults={
                'precio': item['precio'],
                'descripcion': item['descripcion'],
                'disponible': item['disponible'],
            },
        )


def revertir_productos_iniciales(apps, schema_editor):
    Producto = apps.get_model('productos', 'Producto')
    Producto.objects.filter(
        nombre__in=['Pollo entero', 'Papas fritas', 'Gaseosa']
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('productos', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(
            cargar_productos_iniciales,
            reverse_code=revertir_productos_iniciales,
        ),
    ]
