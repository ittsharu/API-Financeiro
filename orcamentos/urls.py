from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views as orcamentos_views

router = DefaultRouter()
router.register(r"orcamentos", orcamentos_views.OrcamentoViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
