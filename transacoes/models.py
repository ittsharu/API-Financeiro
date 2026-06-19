from django.db import models

from categorias.models import Categoria
from metas.models import MetaFinanceira  # Adicione esta linha


# Create your models here.
class Transacao(models.Model):
    meta = models.ForeignKey(MetaFinanceira, on_delete=models.CASCADE)
    data = models.DateField()
    tipo = models.CharField(
        max_length=20,
        choices=[
            ("entrada", "Entrada"),
            ("saida", "Saída"),
            ("transferencia", "Transferência"),
        ],
    )
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    descricao = models.TextField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
