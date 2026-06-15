from rest_framework import serializers
from .models import Despesa


class DespesaSerializer(serializers.ModelSerializer):
    categoria_display = serializers.CharField(source='get_categoria_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Despesa
        fields = [
            'id',
            'descricao',
            'valor',
            'categoria',
            'categoria_display',
            'data_vencimento',
            'data_pagamento',
            'status',
            'status_display',
            'observacao',
            'criado_em',
            'atualizado_em',
        ]
        read_only_fields = ['id', 'criado_em', 'atualizado_em']

    def validate_valor(self, value):
        if value <= 0:
            raise serializers.ValidationError('O valor da despesa deve ser maior que zero.')
        return value
