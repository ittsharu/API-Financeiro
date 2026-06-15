from django.db import models


class Receita(models.Model):
    CATEGORIA_CHOICES = [
        ('salario', 'Salário'),
        ('freelance', 'Freelance'),
        ('investimento', 'Investimento'),
        ('aluguel', 'Aluguel'),
        ('bonus', 'Bônus'),
        ('outros', 'Outros'),
    ]

    STATUS_CHOICES = [
        ('esperado', 'Esperado'),
        ('recebido', 'Recebido'),
        ('cancelado', 'Cancelado'),
    ]

    descricao = models.CharField(max_length=255)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.CharField(max_length=50, choices=CATEGORIA_CHOICES, default='outros')
    data_prevista = models.DateField()
    data_recebimento = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='esperado')
    observacao = models.TextField(blank=True, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'receitas'
        ordering = ['-data_prevista']
        verbose_name = 'Receita'
        verbose_name_plural = 'Receitas'

    def __str__(self):
        return f'{self.descricao} - R$ {self.valor}'
    
    
