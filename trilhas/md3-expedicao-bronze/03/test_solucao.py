import unittest

from solucao import comprar_item


TOCHA = ("Tocha", 1, 2)
CORDA = ("Corda", 3, 3)


class TestCompra(unittest.TestCase):
    def test_compra_com_dinheiro_e_espaco_exatos(self):
        mochila = [CORDA]
        self.assertEqual(comprar_item(mochila, 2, TOCHA, 4), ([CORDA, TOCHA], 0))
        self.assertEqual(mochila, [CORDA])

    def test_recusa_sem_dinheiro_preserva_dinheiro_e_mochila(self):
        mochila = [TOCHA]
        self.assertEqual(comprar_item(mochila, 2, CORDA, 4), ([TOCHA], 2))
        self.assertEqual(mochila, [TOCHA])

    def test_recusa_sem_espaco_preserva_dinheiro_e_mochila(self):
        mochila = [CORDA]
        self.assertEqual(comprar_item(mochila, 5, CORDA, 4), ([CORDA], 5))
        self.assertEqual(mochila, [CORDA])

    def test_guarda_uma_segunda_copia_quando_cabe(self):
        self.assertEqual(comprar_item([TOCHA], 6, TOCHA, 4), ([TOCHA, TOCHA], 4))
