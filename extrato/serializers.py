from rest_framework import serializers

from metas.models import MetaFinanceira

from .models import Extrato


class ExtratoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Extrato
        fields = "__all__"
