from rest_framework import serializers

from metas.models import MetaFinanceira

from .models import Categoria


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = "__all__"
