from django.db import models


# Create your models here.
class Movimentacoes(models.Model):
    id = models.AutoField(primary_key=True)
    data_transacao = models.DateTimeField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    tipo_movimentacao = models.CharField(max_length=10)  # 'entrada' ou 'saida'
    descricao = models.TextField()
    id_usuario = models.IntegerField()  # ou ForeignKey para relacionar com o usuário
