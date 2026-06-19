from rest_framework import serializers

from .models import ContaBancaria


class ContaBancariaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContaBancaria
        fields = "__all__"
