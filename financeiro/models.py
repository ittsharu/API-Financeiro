from django.db import models

class Categoria(models.Model):
  nome = models.CharField(max_length=100)
  tipo = models.CharField(max_length=20)

  def __str__(self):
    return self.nome

class Receita(models.Model):
  descricao = models.CharField(max_length=200)
  valor = models.DecimalField(max_digits=10, decimal_places=2)
  data = models.DateField()
  categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

  def __str__(self):
    return self.descricao
  
class Despesa(models.Model):
  descricao = models.CharField(max_length=200)
  valor = models.DecimalField(max_digits=10, decimal_places=2)
  data = models.DateField()
  categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

  def __str__(self):
    return self.descricao

# Create your models here.
