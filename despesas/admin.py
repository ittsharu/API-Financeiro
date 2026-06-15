from django.contrib import admin
from .models import Despesa


@admin.register(Despesa)
class DespesaAdmin(admin.ModelAdmin):
    list_display = ['id', 'descricao', 'valor', 'categoria', 'data_vencimento', 'status']
    list_filter = ['categoria', 'status']
    search_fields = ['descricao']
    ordering = ['-data_vencimento']
