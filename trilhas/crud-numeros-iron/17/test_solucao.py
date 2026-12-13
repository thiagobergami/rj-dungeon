import unittest

from solucao import excluir, consultar


class TestSolucao(unittest.TestCase):
    def test_consulta_posicao_deslocada_e_posicao_que_sumiu(self):
        numeros = [12, 0, -5]
        self.assertIsNone(excluir(numeros, 0))
        self.assertEqual(numeros, [0, -5])
        self.assertEqual(consultar(numeros, 0), 0)
        self.assertIsNone(consultar(numeros, 2))
        self.assertEqual(numeros, [0, -5])

    def test_consulta_a_mesma_posicao_antes_e_depois_da_exclusao(self):
        numeros = [-7, 8, 3, 8]
        self.assertEqual(consultar(numeros, 1), 8)
        self.assertIsNone(excluir(numeros, 1))
        self.assertEqual(consultar(numeros, 1), 3)
        self.assertEqual(numeros, [-7, 3, 8])

    def test_consulta_depois_de_excluir_o_unico_item(self):
        numeros = [6]
        self.assertEqual(consultar(numeros, 0), 6)
        self.assertIsNone(excluir(numeros, 0))
        self.assertIsNone(consultar(numeros, 0))
        self.assertEqual(numeros, [])

    def test_ignora_o_indice_negativo_nas_duas_operacoes(self):
        numeros = [5, 2]
        self.assertIsNone(excluir(numeros, -1))
        self.assertIsNone(consultar(numeros, -1))
        self.assertEqual(numeros, [5, 2])
