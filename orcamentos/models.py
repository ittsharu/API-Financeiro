from django.db import models

from metas.models import MetaFinanceira


# Create your models here.
class Orcamento(models.Model):
    meta = models.ForeignKey(MetaFinanceira, on_delete=models.CASCADE)
    categoria = models.CharField(max_length=50)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
