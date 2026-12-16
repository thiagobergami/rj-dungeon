import unittest

from solucao import contar_positivos_e_selecionar


class TestSolucao(unittest.TestCase):
    def test_seleciona_zero_e_negativo_sem_contar_como_positivos(self):
        numeros = [-3, -1, 0, 2, 2]
        resultado = contar_positivos_e_selecionar(numeros, -2)
        self.assertEqual(resultado, (2, [-1, 0, 2, 2]))
        self.assertEqual(numeros, [-3, -1, 0, 2, 2])

    def test_conta_positivos_mesmo_sem_selecionados(self):
        numeros = [-3, -1, 0, 2, 2]
        resultado = contar_positivos_e_selecionar(numeros, 3)
        self.assertEqual(resultado, (2, []))
        self.assertEqual(numeros, [-3, -1, 0, 2, 2])

    def test_conta_positivos_abaixo_no_limite_e_acima(self):
        numeros = [8, 1, 4, 6, 8]
        resultado = contar_positivos_e_selecionar(numeros, 4)
        self.assertEqual(resultado, (5, [8, 6, 8]))
        self.assertEqual(numeros, [8, 1, 4, 6, 8])

    def test_sem_positivos_pode_haver_selecionados(self):
        numeros = [0, -2, -1]
        resultado = contar_positivos_e_selecionar(numeros, -2)
        self.assertEqual(resultado, (0, [0, -1]))
        self.assertEqual(numeros, [0, -2, -1])

    def test_lista_vazia(self):
        numeros = []
        resultado = contar_positivos_e_selecionar(numeros, -2)
        self.assertEqual(resultado, (0, []))
        self.assertEqual(numeros, [])

    def test_devolve_lista_nova_quando_todos_entram(self):
        numeros = [5, 2, 5]
        resultado = contar_positivos_e_selecionar(numeros, 0)
        self.assertEqual(resultado, (3, [5, 2, 5]))
        self.assertEqual(numeros, [5, 2, 5])
        self.assertIsNot(resultado[1], numeros)
        outro = contar_positivos_e_selecionar(numeros, 0)
        self.assertIsNot(resultado[1], outro[1])
