import unittest

from solucao import ler_indice


class TestSolucao(unittest.TestCase):
    def test_le_a_posicao_do_meio_do_exemplo(self):
        self.assertEqual(ler_indice([2, 9, -4], 1), 9)

    def test_aceita_indice_zero(self):
        self.assertEqual(ler_indice([4, 3, 2], 0), 4)

    def test_le_o_ultimo_indice_sem_alterar_a_lista(self):
        numeros = [5, 5, 0, -4]
        self.assertEqual(ler_indice(numeros, 3), -4)
        self.assertEqual(numeros, [5, 5, 0, -4])
