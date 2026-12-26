import unittest

from solucao import pagar_exploracao


class TestExploracao(unittest.TestCase):
    def test_gasta_um_ponto_de_descanso(self):
        self.assertEqual(pagar_exploracao(8, 3), (8, 2))

    def test_usa_o_ultimo_ponto_de_descanso_sem_perder_vida(self):
        self.assertEqual(pagar_exploracao(4, 1), (4, 0))

    def test_gasta_vida_quando_o_descanso_ja_esta_zerado(self):
        self.assertEqual(pagar_exploracao(5, 0), (4, 0))

    def test_pode_gastar_o_ultimo_ponto_de_vida(self):
        self.assertEqual(pagar_exploracao(1, 0), (0, 0))
