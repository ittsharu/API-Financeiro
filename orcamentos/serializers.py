from rest_framework import serializers

from categorias.models import Categoria

from .models import Orcamento


class OrcamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Orcamento
        fields = "__all__"
