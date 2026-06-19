from django.db import models


# Create your models here.
class MetaFinanceira(models.Model):
    nome = models.CharField(max_length=100)
    objetivo = models.TextField()
    data_inicio = models.DateField()
    data_fim = models.DateField()
    orcamento_total = models.DecimalField(max_digits=10, decimal_places=2)
