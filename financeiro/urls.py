from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoriaViewSet, ReceitaViewSet, DespesaViewSet

router = DefaultRouter()
router.register(r'categorias', CategoriaViewSet)
router.register(r'receitas', ReceitaViewSet)
router.register(r'despesas', DespesaViewSet)

urlpatterns = [
    path('', include(router.urls)),
]