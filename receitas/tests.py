from django.test import TestCase
from .models import Receita


class ReceitaModelTest(TestCase):
    def setUp(self):
        self.receita = Receita.objects.create(
            descricao='Salário Junho',
            valor=3500.00,
            categoria='salario',
            data_prevista='2026-06-05',
            status='recebido'
        )

    def test_receita_criada(self):
        self.assertEqual(self.receita.descricao, 'Salário Junho')
        self.assertEqual(float(self.receita.valor), 3500.00)

    def test_str_receita(self):
        self.assertIn('Salário Junho', str(self.receita))
