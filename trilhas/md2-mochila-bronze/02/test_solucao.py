import unittest

from solucao import tentar_guardar


class TestSolucao(unittest.TestCase):
    def test_preserva_o_espaco_quando_o_item_nao_cabe(self):
        self.assertEqual(tentar_guardar(3, 1), 1)

    def test_aceita_o_item_que_ocupa_todo_o_espaco(self):
        self.assertEqual(tentar_guardar(1, 1), 0)

    def test_desconta_o_peso_quando_sobra_espaco(self):
        self.assertEqual(tentar_guardar(2, 5), 3)

    def test_zero_preserva_o_espaco_positivo(self):
        self.assertEqual(tentar_guardar(0, 4), 4)

    def test_zero_com_espaco_zero_devolve_zero(self):
        self.assertEqual(tentar_guardar(0, 0), 0)

    def test_recusa_peso_positivo_com_espaco_zero(self):
        self.assertEqual(tentar_guardar(2, 0), 0)
