import unittest

from solucao import esta_acima_do_limite


class TestSolucao(unittest.TestCase):
    def test_devolve_false_quando_os_valores_sao_iguais(self):
        self.assertIs(esta_acima_do_limite(4, 4), False)

    def test_devolve_true_quando_o_numero_supera_o_limite(self):
        self.assertIs(esta_acima_do_limite(-2, -6), True)

    def test_devolve_true_quando_supera_um_limite_positivo(self):
        self.assertIs(esta_acima_do_limite(7, 4), True)

    def test_exclui_a_igualdade_com_limite_negativo(self):
        self.assertIs(esta_acima_do_limite(-3, -3), False)

    def test_devolve_false_quando_o_numero_fica_abaixo_do_limite(self):
        self.assertIs(esta_acima_do_limite(0, 1), False)

    def test_zero_pode_superar_um_limite_negativo(self):
        self.assertIs(esta_acima_do_limite(0, -1), True)
