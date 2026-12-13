import unittest

from solucao import atualizar


class TestSolucao(unittest.TestCase):
    def test_substitui_so_a_posicao_indicada(self):
        numeros = [7, 3, 7]
        self.assertIsNone(atualizar(numeros, 2, -4))
        self.assertEqual(numeros, [7, 3, -4])

    def test_substitui_o_unico_item_por_zero(self):
        numeros = [18]
        self.assertIsNone(atualizar(numeros, 0, 0))
        self.assertEqual(numeros, [0])

    def test_preserva_a_ordem_dos_outros_itens(self):
        numeros = [12, 3, -5, 7]
        self.assertIsNone(atualizar(numeros, 1, 12))
        self.assertEqual(numeros, [12, 12, -5, 7])
