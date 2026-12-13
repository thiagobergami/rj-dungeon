import unittest

from solucao import adicionar


class TestSolucao(unittest.TestCase):
    def test_duas_inclusoes_preservam_ordem_e_repeticao(self):
        numeros = [7, 0]
        adicionar(numeros, -4)
        self.assertEqual(numeros, [7, 0, -4])
        adicionar(numeros, 7)
        self.assertEqual(numeros, [7, 0, -4, 7])

    def test_inclui_zero_na_lista_vazia(self):
        numeros = []
        adicionar(numeros, 0)
        self.assertEqual(numeros, [0])

    def test_altera_a_lista_que_o_chamador_passou(self):
        numeros = [4, -21]
        adicionar(numeros, 86)
        self.assertEqual(numeros, [4, -21, 86])

    def test_adicionar_retorna_none(self):
        self.assertIsNone(adicionar([23], 61))
