import unittest

from solucao import somar_acima_do_limite


class TestSolucao(unittest.TestCase):
    def test_soma_negativos_repetidos_acima_do_limite(self):
        numeros = [-4, -2, -2, 1, -3]
        resultado = somar_acima_do_limite(numeros, -3)
        self.assertEqual(resultado, -3)
        self.assertEqual(numeros, [-4, -2, -2, 1, -3])

    def test_continua_apos_valores_abaixo_e_no_limite(self):
        numeros = [9, 1, 4, 6]
        resultado = somar_acima_do_limite(numeros, 4)
        self.assertEqual(resultado, 15)
        self.assertEqual(numeros, [9, 1, 4, 6])

    def test_sem_selecionados_retorna_zero(self):
        numeros = [2, -1, 3]
        resultado = somar_acima_do_limite(numeros, 3)
        self.assertEqual(resultado, 0)
        self.assertEqual(numeros, [2, -1, 3])

    def test_lista_vazia_retorna_zero(self):
        numeros = []
        resultado = somar_acima_do_limite(numeros, -10)
        self.assertEqual(resultado, 0)
        self.assertEqual(numeros, [])

    def test_soma_cada_ocorrencia_com_limite_zero(self):
        numeros = [4, -1, 4, 0, 2]
        resultado = somar_acima_do_limite(numeros, 0)
        self.assertEqual(resultado, 10)
        self.assertEqual(numeros, [4, -1, 4, 0, 2])
