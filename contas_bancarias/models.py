from django.db import models


# Create your models here.
class ContasBancarias(models.Model):
    id = models.AutoField(primary_key=True)
    numero_conta = models.CharField(max_length=20)
    nome_titular = models.CharField(max_length=100)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    saldo_inicial = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
