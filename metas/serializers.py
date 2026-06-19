from rest_framework import serializers

from .models import MetaFinanceira


class MetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = MetaFinanceira
        fields = "__all__"
