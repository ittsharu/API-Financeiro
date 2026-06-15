from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/despesas/', include('despesas.urls')),
    path('api/receitas/', include('receitas.urls')),
    path('api/metas/', include('metas.urls')),
]