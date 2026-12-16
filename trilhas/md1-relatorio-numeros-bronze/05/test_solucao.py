import unittest

from solucao import contar_acima_do_limite


class TestSolucao(unittest.TestCase):
    def test_conta_os_dois_valores_do_exemplo(self):
        numeros = [-3, 0, -1, 2]
        resultado = contar_acima_do_limite(numeros, -1)
        self.assertEqual(resultado, 2)
        self.assertEqual(numeros, [-3, 0, -1, 2])

    def test_inclui_negativos_e_repeticoes(self):
        numeros = [-4, -2, -2, 0]
        resultado = contar_acima_do_limite(numeros, -4)
        self.assertEqual(resultado, 3)
        self.assertEqual(numeros, [-4, -2, -2, 0])

    def test_conta_repeticoes_acima_de_um_limite_positivo(self):
        numeros = [5, 1, 3, 5]
        self.assertEqual(contar_acima_do_limite(numeros, 3), 2)
        self.assertEqual(numeros, [5, 1, 3, 5])

    def test_exclui_todas_as_ocorrencias_iguais(self):
        numeros = [6, 6, 2]
        resultado = contar_acima_do_limite(numeros, 6)
        self.assertEqual(resultado, 0)
        self.assertEqual(numeros, [6, 6, 2])

    def test_conta_zero_na_lista_vazia(self):
        numeros = []
        resultado = contar_acima_do_limite(numeros, 9)
        self.assertEqual(resultado, 0)
        self.assertEqual(numeros, [])
