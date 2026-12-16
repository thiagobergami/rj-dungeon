import unittest

from solucao import somas_parciais


class TestSolucao(unittest.TestCase):
    def test_registra_cada_soma_do_exemplo(self):
        numeros = [5, -3, 2]
        resultado = somas_parciais(numeros)
        self.assertEqual(resultado, [5, 2, 4])
        self.assertIsNot(resultado, numeros)
        self.assertEqual(numeros, [5, -3, 2])

    def test_registra_o_zero_e_cada_repeticao(self):
        numeros = [-3, 0, 2, 2]
        resultado = somas_parciais(numeros)
        self.assertEqual(resultado, [-3, -3, -1, 1])
        self.assertIsNot(resultado, numeros)
        self.assertEqual(numeros, [-3, 0, 2, 2])

    def test_registra_um_unico_item(self):
        numeros = [9]
        resultado = somas_parciais(numeros)
        self.assertEqual(resultado, [9])
        self.assertIsNot(resultado, numeros)
        self.assertEqual(numeros, [9])

    def test_aceita_lista_vazia(self):
        numeros = []
        resultado = somas_parciais(numeros)
        self.assertEqual(resultado, [])
        self.assertIsNot(resultado, numeros)
        self.assertEqual(numeros, [])
