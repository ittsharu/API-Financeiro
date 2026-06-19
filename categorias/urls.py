from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views as categorias_views

router = DefaultRouter()
router.register(r"categorias", categorias_views.CategoriaViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
