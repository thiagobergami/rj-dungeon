import unittest

from solucao import posicao_existe


class TestSolucao(unittest.TestCase):
    def test_primeiro_indice_existe(self):
        self.assertIs(posicao_existe([8, -2, 0], 0), True)

    def test_ultimo_indice_existe(self):
        self.assertIs(posicao_existe([-6, -6], 1), True)

    def test_indice_negativo_nao_existe(self):
        self.assertIs(posicao_existe([8, -2, 0], -1), False)

    def test_indice_igual_ao_tamanho_nao_existe(self):
        self.assertIs(posicao_existe([8, -2, 0], 3), False)

    def test_indice_maior_que_tamanho_nao_existe(self):
        self.assertIs(posicao_existe([13], 40), False)

    def test_lista_vazia_nao_tem_indice_zero(self):
        self.assertIs(posicao_existe([], 0), False)
