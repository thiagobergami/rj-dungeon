import unittest

from solucao import excluir


class TestSolucao(unittest.TestCase):
    def test_exclui_so_a_posicao_indicada_e_desloca_o_seguinte(self):
        numeros = [4, 1, 4, 9]
        self.assertIsNone(excluir(numeros, 2))
        self.assertEqual(numeros, [4, 1, 9])
        self.assertEqual(numeros[2], 9)

    def test_exclui_primeiro_e_preserva_ordem(self):
        numeros = [2, -3, 0]
        self.assertIsNone(excluir(numeros, 0))
        self.assertEqual(numeros, [-3, 0])

    def test_excluir_o_unico_item_esvazia_a_lista(self):
        numeros = [10]
        self.assertIsNone(excluir(numeros, 0))
        self.assertEqual(numeros, [])
