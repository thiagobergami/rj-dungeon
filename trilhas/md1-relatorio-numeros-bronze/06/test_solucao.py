import unittest

from solucao import selecionar_acima_do_limite


class TestSolucao(unittest.TestCase):
    def test_mantem_a_ordem_e_as_repeticoes_do_exemplo(self):
        numeros = [5, 1, 4, 5, 3]
        resultado = selecionar_acima_do_limite(numeros, 3)
        self.assertEqual(resultado, [5, 4, 5])
        self.assertIsNot(resultado, numeros)
        self.assertEqual(numeros, [5, 1, 4, 5, 3])

    def test_inclui_negativos_e_zero(self):
        numeros = [-3, 0, -2, -4]
        resultado = selecionar_acima_do_limite(numeros, -4)
        self.assertEqual(resultado, [-3, 0, -2])
        self.assertIsNot(resultado, numeros)
        self.assertEqual(numeros, [-3, 0, -2, -4])

    def test_devolve_lista_vazia_sem_selecionados(self):
        numeros = [0, 8, -2]
        resultado = selecionar_acima_do_limite(numeros, 8)
        self.assertEqual(resultado, [])
        self.assertIsNot(resultado, numeros)
        self.assertEqual(numeros, [0, 8, -2])

    def test_seleciona_todos_os_itens(self):
        numeros = [8, 4, 4]
        resultado = selecionar_acima_do_limite(numeros, 2)
        self.assertEqual(resultado, [8, 4, 4])
        self.assertIsNot(resultado, numeros)
        self.assertEqual(numeros, [8, 4, 4])

    def test_aceita_lista_vazia(self):
        numeros = []
        resultado = selecionar_acima_do_limite(numeros, 0)
        self.assertEqual(resultado, [])
        self.assertIsNot(resultado, numeros)
        self.assertEqual(numeros, [])
