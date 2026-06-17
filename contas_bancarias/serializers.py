from rest_framework import serializers

from .models import ContasBancarias


class ContasBancariasSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContasBancarias
        fields = ["id", "numero_conta", "nome_titular", "saldo_inicial"]
