from typing import Optional

import strawberry
import strawberry_django

from productos.models import Producto


@strawberry_django.type(Producto, name='Producto')
class ProductoType:
    id: strawberry.ID
    nombre: str
    precio: float
    descripcion: str
    disponible: bool


def _obtener_producto_por_id(producto_id: strawberry.ID) -> Optional[Producto]:
    try:
        pk = int(str(producto_id))
    except (TypeError, ValueError):
        return None
    return Producto.objects.filter(pk=pk).first()


@strawberry.type
class Query:
    @strawberry.field
    def mensaje(self) -> str:
        return '¡Bienvenido a la API GraphQL de Rey Pollo con Django!'

    @strawberry.field
    def productos(self) -> list[ProductoType]:
        return list(Producto.objects.all())

    @strawberry.field
    def producto(self, id: strawberry.ID) -> Optional[ProductoType]:
        return _obtener_producto_por_id(id)


@strawberry.type
class Mutation:
    @strawberry.mutation
    def agregar_producto(
        self,
        nombre: str,
        precio: float,
        descripcion: Optional[str] = '',
        disponible: bool = True,
    ) -> ProductoType:
        nombre_limpio = nombre.strip()
        if not nombre_limpio:
            raise ValueError('El nombre del producto es obligatorio.')
        if precio < 0:
            raise ValueError('El precio no puede ser negativo.')

        return Producto.objects.create(
            nombre=nombre_limpio,
            precio=precio,
            descripcion=(descripcion or '').strip(),
            disponible=disponible,
        )

    @strawberry.mutation
    def actualizar_producto(
        self,
        id: strawberry.ID,
        nombre: Optional[str] = None,
        precio: Optional[float] = None,
        descripcion: Optional[str] = None,
        disponible: Optional[bool] = None,
    ) -> Optional[ProductoType]:
        producto = _obtener_producto_por_id(id)
        if producto is None:
            return None

        if nombre is not None:
            nombre_limpio = nombre.strip()
            if not nombre_limpio:
                raise ValueError('El nombre del producto no puede quedar vacío.')
            producto.nombre = nombre_limpio

        if precio is not None:
            if precio < 0:
                raise ValueError('El precio no puede ser negativo.')
            producto.precio = precio

        if descripcion is not None:
            producto.descripcion = descripcion.strip()

        if disponible is not None:
            producto.disponible = disponible

        producto.save()
        return producto

    @strawberry.mutation
    def eliminar_producto(self, id: strawberry.ID) -> bool:
        producto = _obtener_producto_por_id(id)
        if producto is None:
            return False
        producto.delete()
        return True


schema = strawberry.Schema(query=Query, mutation=Mutation)
