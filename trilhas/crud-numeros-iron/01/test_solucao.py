import unittest

from solucao import numero_inicial


class TestSolucao(unittest.TestCase):
    def test_devolve_sete_como_inteiro(self):
        resultado = numero_inicial()
        self.assertEqual(resultado, 7)
        self.assertIs(type(resultado), int)
