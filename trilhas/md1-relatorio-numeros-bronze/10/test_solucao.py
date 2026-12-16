import unittest

from solucao import selecionar_e_somar


class TestSolucao(unittest.TestCase):
    def test_mantem_ordem_e_soma_repeticoes(self):
        numeros = [7, 2, 5, 7, -1]
        resultado = selecionar_e_somar(numeros, 2)
        self.assertEqual(resultado, ([7, 5, 7], 19))
        self.assertEqual(numeros, [7, 2, 5, 7, -1])

    def test_inclui_zero_e_admite_soma_negativa(self):
        numeros = [-3, -5, 0, 1]
        resultado = selecionar_e_somar(numeros, -5)
        self.assertEqual(resultado, ([-3, 0, 1], -2))
        self.assertEqual(numeros, [-3, -5, 0, 1])

    def test_sem_selecionados_devolve_lista_vazia_e_zero(self):
        numeros = [1, 3, -4]
        resultado = selecionar_e_somar(numeros, 3)
        self.assertEqual(resultado, ([], 0))
        self.assertEqual(numeros, [1, 3, -4])

    def test_lista_vazia(self):
        numeros = []
        resultado = selecionar_e_somar(numeros, 0)
        self.assertEqual(resultado, ([], 0))
        self.assertEqual(numeros, [])

    def test_devolve_lista_nova_quando_todos_entram(self):
        numeros = [6, 2, 3]
        resultado = selecionar_e_somar(numeros, 1)
        self.assertEqual(resultado, ([6, 2, 3], 11))
        self.assertEqual(numeros, [6, 2, 3])
        self.assertIsNot(resultado[0], numeros)
        outro = selecionar_e_somar(numeros, 1)
        self.assertIsNot(resultado[0], outro[0])
