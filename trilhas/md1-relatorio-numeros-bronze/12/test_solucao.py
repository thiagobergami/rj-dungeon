import unittest

from solucao import gerar_relatorio


class TestSolucao(unittest.TestCase):
    def test_conta_positivo_igual_ao_limite_sem_selecionar(self):
        numeros = [-3, 5, 0, 2, 5, -1]
        resultado = gerar_relatorio(numeros, 2)
        self.assertEqual(resultado, (3, [5, 5], 10))
        self.assertEqual(numeros, [-3, 5, 0, 2, 5, -1])

    def test_preserva_ordem_e_conta_positivos_abaixo_do_limite(self):
        numeros = [9, 1, 5, 7, 0, 9]
        resultado = gerar_relatorio(numeros, 5)
        self.assertEqual(resultado, (5, [9, 7, 9], 25))
        self.assertEqual(numeros, [9, 1, 5, 7, 0, 9])

    def test_limite_negativo_permite_soma_negativa(self):
        numeros = [-4, 0, -5, 2, -1, -4]
        resultado = gerar_relatorio(numeros, -5)
        self.assertEqual(resultado, (1, [-4, 0, 2, -1, -4], -7))
        self.assertEqual(numeros, [-4, 0, -5, 2, -1, -4])

    def test_sem_selecionados_mantem_contagem_e_soma_zero(self):
        numeros = [1, 3, -2]
        resultado = gerar_relatorio(numeros, 4)
        self.assertEqual(resultado, (2, [], 0))
        self.assertEqual(numeros, [1, 3, -2])

    def test_zero_nao_e_positivo_nem_supera_limite_zero(self):
        numeros = [0, -1, 0]
        resultado = gerar_relatorio(numeros, 0)
        self.assertEqual(resultado, (0, [], 0))
        self.assertEqual(numeros, [0, -1, 0])

    def test_lista_vazia(self):
        numeros = []
        resultado = gerar_relatorio(numeros, -3)
        self.assertEqual(resultado, (0, [], 0))
        self.assertEqual(numeros, [])

    def test_devolve_lista_nova_quando_todos_entram(self):
        numeros = [3, -3, 0]
        resultado = gerar_relatorio(numeros, -4)
        self.assertEqual(resultado, (1, [3, -3, 0], 0))
        self.assertEqual(numeros, [3, -3, 0])
        self.assertIsNot(resultado[1], numeros)
        outro = gerar_relatorio(numeros, -4)
        self.assertIsNot(resultado[1], outro[1])
