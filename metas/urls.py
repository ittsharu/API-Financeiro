from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views as metas_views

router = DefaultRouter()
router.register(r"metas", metas_views.MetaViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
