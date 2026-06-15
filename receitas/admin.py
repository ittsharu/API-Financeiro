from django.contrib import admin
from .models import Receita


@admin.register(Receita)
class ReceitaAdmin(admin.ModelAdmin):
    list_display = ['id', 'descricao', 'valor', 'categoria', 'data_prevista', 'status']
    list_filter = ['categoria', 'status']
    search_fields = ['descricao']
    ordering = ['-data_prevista']
