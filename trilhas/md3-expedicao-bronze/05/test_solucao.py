import unittest

from solucao import descansar


class TestDescanso(unittest.TestCase):
    def test_recupera_tres_de_vida_e_recarrega_descanso(self):
        self.assertEqual(descansar(4, 1, 8, 3), (7, 3))

    def test_para_a_cura_no_maximo_de_vida(self):
        self.assertEqual(descansar(7, 0, 8, 3), (8, 3))

    def test_usa_os_limites_recebidos(self):
        self.assertEqual(descansar(9, 5, 10, 5), (10, 5))

    def test_completa_a_barra_mesmo_quando_a_vida_ja_esta_cheia(self):
        self.assertEqual(descansar(8, 0, 8, 3), (8, 3))
