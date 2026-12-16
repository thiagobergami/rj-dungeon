import unittest

from solucao import registrar_espacos


class TestSolucao(unittest.TestCase):
    def test_registra_o_saldo_da_recusa_entre_itens_aceitos(self):
        self.assertEqual(registrar_espacos([4, 3, 1], 5), [1, 1, 0])

    def test_continua_depois_de_recusas_iniciais_e_intermediarias(self):
        self.assertEqual(registrar_espacos([8, 3, 5, 1], 6), [6, 3, 3, 2])

    def test_aceita_o_item_que_ocupa_todo_o_espaco(self):
        self.assertEqual(registrar_espacos([4], 4), [0])

    def test_registra_cada_tentativa_com_capacidade_zero(self):
        self.assertEqual(registrar_espacos([0, 2, 0], 0), [0, 0, 0])

    def test_devolve_lista_vazia_para_entrada_vazia(self):
        pesos = []
        resultado = registrar_espacos(pesos, 5)
        self.assertEqual(resultado, [])
        self.assertIsNot(resultado, pesos)

    def test_preserva_a_entrada(self):
        pesos = [6, 2, 8, 1]
        registrar_espacos(pesos, 5)
        self.assertEqual(pesos, [6, 2, 8, 1])
