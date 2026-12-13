import unittest

from solucao import guardar_numero


class TestSolucao(unittest.TestCase):
    def test_devolve_o_negativo_do_exemplo(self):
        self.assertEqual(guardar_numero(-8), -8)

    def test_devolve_o_positivo_recebido(self):
        self.assertEqual(guardar_numero(19), 19)

    def test_aceita_zero(self):
        self.assertEqual(guardar_numero(0), 0)
