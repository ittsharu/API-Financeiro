from django.db import models

from metas.models import MetaFinanceira


# Create your models here.
class Extrato(models.Model):
    meta = models.ForeignKey(MetaFinanceira, on_delete=models.CASCADE)
    data_transacao = models.DateField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    saldo_atual = models.DecimalField(max_digits=10, decimal_places=2)
