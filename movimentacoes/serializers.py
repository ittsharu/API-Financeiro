from rest_framework import serializers

from .models import Movimentacoes


class MovimentacoesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movimentacoes
        fields = ["id", "data_transacao", "valor", "tipo_movimentacao", "descricao"]
