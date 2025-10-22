from django.urls import path
from ApiCore.views import DynamicModelViewSet

urlpatterns = [
    # Ruta para listar y crear registros
    path('<str:app_name>/<str:model_name>/', DynamicModelViewSet.as_view({
        'get': 'list',
        'post': 'create'
    })),

    # Ruta para operaciones sobre un registro específico
    path('<str:app_name>/<str:model_name>/<str:pk>/', DynamicModelViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'delete': 'destroy'
    })),
]
