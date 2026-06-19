# In your main project's urls.py
from django.contrib import admin
from django.urls import include, path
from rest_framework import routers

from categorias.views import CategoriaViewSet
from extrato.views import ExtratoViewSet
from metas.views import MetaViewSet
from orcamentos.views import OrcamentoViewSet
from transacoes.views import TransacaoViewSet

# Create a router and register our viewsets with it
router = routers.DefaultRouter()

router.register(r"metas", MetaViewSet)
router.register(r"categorias", CategoriaViewSet)
router.register(r"transacoes", TransacaoViewSet)
router.register(r"orcamentos", OrcamentoViewSet)
router.register(r"extrato", ExtratoViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),  # Use a central api.urls file
]
