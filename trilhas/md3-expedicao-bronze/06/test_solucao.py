import unittest

from solucao import atacar


class TestAtaque(unittest.TestCase):
    def test_monstro_sobrevivente_revida(self):
        self.assertEqual(atacar(8, 3), (7, 1))

    def test_monstro_com_vida_exata_para_a_derrota_nao_revida(self):
        self.assertEqual(atacar(5, 2), (5, 0))

    def test_vida_do_monstro_para_em_zero(self):
        self.assertEqual(atacar(4, 1), (4, 0))

    def test_revide_pode_zerar_a_vida_do_jogador(self):
        self.assertEqual(atacar(1, 5), (0, 3))
