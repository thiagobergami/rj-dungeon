import unittest

from solucao import contar_numeros


class TestSolucao(unittest.TestCase):
    def test_conta_os_numeros_repetidos_do_exemplo(self):
        self.assertEqual(contar_numeros([7, -2, 7]), 3)

    def test_conta_zero_em_uma_lista_vazia(self):
        quantidade = contar_numeros([])
        self.assertEqual(quantidade, 0)
        self.assertIs(type(quantidade), int)

    def test_conta_e_preserva_a_lista_recebida(self):
        numeros = [-7, 0, 2, 4]
        self.assertEqual(contar_numeros(numeros), 4)
        self.assertEqual(numeros, [-7, 0, 2, 4])
