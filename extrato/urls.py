from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views as extrato_views

router = DefaultRouter()
router.register(r"extrato", extrato_views.ExtratoViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
