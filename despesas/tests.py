from django.test import TestCase
from .models import Despesa


class DespesaModelTest(TestCase):
    def setUp(self):
        self.despesa = Despesa.objects.create(
            descricao='Aluguel',
            valor=1500.00,
            categoria='moradia',
            data_vencimento='2026-06-10',
            status='pendente'
        )

    def test_despesa_criada(self):
        self.assertEqual(self.despesa.descricao, 'Aluguel')
        self.assertEqual(float(self.despesa.valor), 1500.00)

    def test_str_despesa(self):
        self.assertIn('Aluguel', str(self.despesa))
