from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from django.views.decorators.csrf import csrf_exempt
from rest_framework.routers import DefaultRouter
from strawberry.django.views import GraphQLView

from productos.schema import schema
from productos.views import ProductoViewSet

router = DefaultRouter()
router.register(r'productos', ProductoViewSet, basename='producto')


def inicio_api(request):
    return JsonResponse(
        {
            'proyecto': 'API Restaurante Rey Pollo (Django + GraphQL + REST)',
            'endpoints': {
                'graphql': 'http://127.0.0.1:8000/graphql/',
                'rest_productos': 'http://127.0.0.1:8000/api/productos/',
                'admin': 'http://127.0.0.1:8000/admin/',
            },
        }
    )


urlpatterns = [
    path('', inicio_api, name='inicio-api'),
    path('admin/', admin.site.urls),
    path(
        'graphql/',
        csrf_exempt(GraphQLView.as_view(schema=schema, graphql_ide='graphiql')),
        name='graphql',
    ),
    path('api/', include(router.urls)),
]
