import unittest

from solucao import item_cabe, peso_mochila


class TestMochila(unittest.TestCase):
    def test_soma_pesos_de_todos_os_itens_inclusive_repetidos(self):
        mochila = [("Tocha", 1, 2), ("Corda", 3, 3), ("Tocha", 1, 2)]
        self.assertEqual(peso_mochila(mochila), 5)

    def test_mochila_vazia_pesa_zero(self):
        self.assertEqual(peso_mochila([]), 0)

    def test_aceita_item_que_ocupa_todo_o_espaco_livre(self):
        self.assertIs(item_cabe([("Corda", 3, 3)], ("Tocha", 1, 2), 4), True)

    def test_compara_com_espaco_livre_em_vez_da_capacidade_total(self):
        self.assertIs(item_cabe([("Corda", 3, 3)], ("Corda", 3, 3), 4), False)

    def test_aceita_item_de_peso_zero_na_mochila_cheia(self):
        self.assertIs(item_cabe([("Corda", 3, 3)], ("Papel", 0, 1), 3), True)
