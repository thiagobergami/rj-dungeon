import unittest

from solucao import montar_lista


class TestSolucao(unittest.TestCase):
    def test_preserva_a_repeticao_do_exemplo(self):
        self.assertEqual(montar_lista(8, -3, 8), [8, -3, 8])

    def test_mantem_a_ordem_de_tres_valores_distintos(self):
        self.assertEqual(montar_lista(4, 0, 12), [4, 0, 12])

    def test_mantem_tres_valores_iguais(self):
        self.assertEqual(montar_lista(3, 3, 3), [3, 3, 3])
