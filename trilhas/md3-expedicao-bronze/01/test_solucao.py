import unittest

from solucao import descrever_estado


class TestEstado(unittest.TestCase):
    def test_mostra_os_quatro_campos_com_uma_corda(self):
        self.assertEqual(
            descrever_estado(7, [("Corda", 3, 3)], 3, 1, 3, 4),
            "Vida: 7\nMochila: Corda (3/4)\nDinheiro: 3\nDescanso: 1",
        )

    def test_mostra_mochila_vazia_e_valores_zero(self):
        self.assertEqual(
            descrever_estado(0, [], 0, 0, 0, 4),
            "Vida: 0\nMochila: vazia (0/4)\nDinheiro: 0\nDescanso: 0",
        )

    def test_mostra_itens_repetidos_na_ordem_das_compras(self):
        mochila = [("Tocha", 1, 2), ("Corda", 3, 3), ("Tocha", 1, 2)]
        self.assertEqual(
            descrever_estado(5, mochila, 2, 3, 5, 6),
            "Vida: 5\nMochila: Tocha, Corda, Tocha (5/6)\nDinheiro: 2\nDescanso: 3",
        )
