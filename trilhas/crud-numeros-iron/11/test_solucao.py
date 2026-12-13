import unittest

from solucao import consultar


class TestSolucao(unittest.TestCase):
    def test_retorna_valor_da_posicao_e_preserva_a_lista(self):
        numeros = [8, 0, -2]
        self.assertEqual(consultar(numeros, 1), 0)
        self.assertEqual(numeros, [8, 0, -2])

    def test_retorna_primeiro_valor_negativo(self):
        self.assertEqual(consultar([-41, 12], 0), -41)

    def test_retorna_ultimo_valor_mesmo_se_repetido(self):
        self.assertEqual(consultar([6, 0, 6], 2), 6)

    def test_indice_negativo_retorna_none_e_preserva_a_lista(self):
        numeros = [8, 0, -2]
        self.assertIsNone(consultar(numeros, -1))
        self.assertEqual(numeros, [8, 0, -2])

    def test_indice_igual_ao_tamanho_retorna_none(self):
        self.assertIsNone(consultar([8, 0, -2], 3))

    def test_indice_maior_que_tamanho_retorna_none(self):
        self.assertIsNone(consultar([26, 3], 8))

    def test_lista_vazia_retorna_none(self):
        self.assertIsNone(consultar([], 0))
