import unittest

from solucao import indice_negativo


class TestSolucao(unittest.TestCase):
    def test_menos_um_e_negativo(self):
        self.assertIs(indice_negativo(-1), True)

    def test_outro_numero_negativo(self):
        self.assertIs(indice_negativo(-37), True)

    def test_zero_nao_e_negativo(self):
        self.assertIs(indice_negativo(0), False)

    def test_positivo_nao_e_negativo(self):
        self.assertIs(indice_negativo(4), False)
