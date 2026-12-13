import unittest

from solucao import ler_primeiro


class TestSolucao(unittest.TestCase):
    def test_devolve_o_primeiro_elemento_do_exemplo(self):
        self.assertEqual(ler_primeiro([13, 4, 9]), 13)

    def test_le_uma_lista_com_um_unico_elemento(self):
        self.assertEqual(ler_primeiro([-5]), -5)

    def test_preserva_os_elementos_da_lista(self):
        numeros = [0, 19, -1]
        self.assertEqual(ler_primeiro(numeros), 0)
        self.assertEqual(numeros, [0, 19, -1])
