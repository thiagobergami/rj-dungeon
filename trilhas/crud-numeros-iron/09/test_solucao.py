import unittest

from solucao import indice_alem_da_lista


class TestSolucao(unittest.TestCase):
    def test_indice_igual_ao_tamanho(self):
        self.assertIs(indice_alem_da_lista([7, 2, 7], 3), True)

    def test_indice_maior_que_o_tamanho(self):
        self.assertIs(indice_alem_da_lista([23, -4], 9), True)

    def test_ultimo_indice_fica_abaixo_do_tamanho(self):
        self.assertIs(indice_alem_da_lista([7, 2, 7], 2), False)

    def test_zero_em_lista_vazia_atinge_o_limite(self):
        self.assertIs(indice_alem_da_lista([], 0), True)

    def test_zero_em_lista_unitaria_fica_abaixo_do_limite(self):
        self.assertIs(indice_alem_da_lista([0], 0), False)

    def test_negativo_fica_abaixo_do_limite_superior(self):
        self.assertIs(indice_alem_da_lista([12, 13], -1), False)
