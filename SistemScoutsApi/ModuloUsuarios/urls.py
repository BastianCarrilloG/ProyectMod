from django.urls import path, include
from rest_framework.routers import DefaultRouter
from ModuloUsuarios.views import UsuarioViewSet, login, perfil_usuario

router = DefaultRouter()
router.register(r'usuarios', UsuarioViewSet, basename='usuario')

urlpatterns = [
    path('', include(router.urls)),
    path('login/', login, name='login'),
    path('perfil/', perfil_usuario, name='perfil_usuario'),
]
