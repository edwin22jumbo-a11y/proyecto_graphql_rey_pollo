from rest_framework import viewsets

from productos.models import Producto
from productos.serializers import ProductoSerializer


class ProductoViewSet(viewsets.ModelViewSet):
    """
    Endpoint REST completo en /api/productos/ para comparar REST vs GraphQL
    sobre exactamente el mismo modelo y base de datos.
    """

    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
