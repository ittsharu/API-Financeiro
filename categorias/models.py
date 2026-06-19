from django.db import models

from metas.models import MetaFinanceira  # Adicione esta linha


# Create your models here.
class Categoria(models.Model):
    meta = models.ForeignKey(MetaFinanceira, on_delete=models.CASCADE)
    nome = models.CharField(max_length=50)
    orcamento = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
