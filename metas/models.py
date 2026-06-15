from django.db import models


class MetaFinanceira(models.Model):
    nome = models.CharField(max_length=100)
    valor_objetivo = models.DecimalField(max_digits=10, decimal_places=2)
    valor_atual = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    data_limite = models.DateField()
    observacao = models.TextField(blank=True, null=True)

    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'metas_financeiras'
        ordering = ['data_limite']
        verbose_name = 'Meta Financeira'
        verbose_name_plural = 'Metas Financeiras'

    def __str__(self):
        return self.nome