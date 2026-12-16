import unittest

from solucao import somar_numeros


class TestSolucao(unittest.TestCase):
    def test_soma_os_tres_valores_do_exemplo(self):
        numeros = [5, -3, 2]
        resultado = somar_numeros(numeros)
        self.assertEqual(resultado, 4)
        self.assertEqual(numeros, [5, -3, 2])

    def test_soma_repeticoes_e_termina_negativo(self):
        numeros = [-6, 3, 0, -6]
        resultado = somar_numeros(numeros)
        self.assertEqual(resultado, -9)
        self.assertEqual(numeros, [-6, 3, 0, -6])

    def test_soma_valores_que_se_anulam(self):
        numeros = [8, -8]
        resultado = somar_numeros(numeros)
        self.assertEqual(resultado, 0)
        self.assertEqual(numeros, [8, -8])

    def test_comeca_em_zero_na_lista_vazia(self):
        numeros = []
        resultado = somar_numeros(numeros)
        self.assertEqual(resultado, 0)
        self.assertEqual(numeros, [])
