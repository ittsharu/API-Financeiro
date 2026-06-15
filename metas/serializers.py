from rest_framework import serializers
from .models import MetaFinanceira


class MetaFinanceiraSerializer(serializers.ModelSerializer):

    class Meta:
        model = MetaFinanceira
        fields = '__all__'

    def validate_valor_objetivo(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                'O valor objetivo deve ser maior que zero.'
            )
        return value