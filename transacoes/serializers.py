from rest_framework import serializers

from categorias.models import Categoria
from metas.models import MetaFinanceira

from .models import Transacao


class TransacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transacao
        fields = "__all__"
