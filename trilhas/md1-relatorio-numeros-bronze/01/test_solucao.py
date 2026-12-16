import unittest

from solucao import copiar_numeros


class TestSolucao(unittest.TestCase):
    def test_copia_o_exemplo_com_repeticao(self):
        self.assertEqual(copiar_numeros([3, -1, 3]), [3, -1, 3])

    def test_preserva_a_ordem_de_uma_lista_inedita(self):
        self.assertEqual(copiar_numeros([4, 0, -7, 1, 0]), [4, 0, -7, 1, 0])

    def test_devolve_uma_nova_lista_e_preserva_a_entrada(self):
        numeros = [-8, 2, -8, 0]
        copia = copiar_numeros(numeros)

        self.assertIsInstance(copia, list)
        self.assertIsNot(copia, numeros)
        self.assertEqual(numeros, [-8, 2, -8, 0])

    def test_copia_uma_lista_vazia(self):
        numeros = []
        copia = copiar_numeros(numeros)

        self.assertEqual(copia, [])
        self.assertIsNot(copia, numeros)
