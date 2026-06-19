from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views as transacoes_views

router = DefaultRouter()
router.register(r"transacoes", transacoes_views.TransacaoViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
