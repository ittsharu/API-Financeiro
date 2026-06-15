from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import MetaFinanceiraViewSet

router = DefaultRouter()
router.register(r'', MetaFinanceiraViewSet, basename='meta')

urlpatterns = [
    path('', include(router.urls)),
]