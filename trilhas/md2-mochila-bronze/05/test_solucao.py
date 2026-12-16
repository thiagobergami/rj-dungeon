import unittest

from solucao import montar_mochila


class TestSolucao(unittest.TestCase):
    def test_aceita_peso_igual_ao_espaco_livre_depois_de_recusar(self):
        self.assertEqual(montar_mochila([4, 3, 1], 5), [4, 1])

    def test_mantem_ordem_e_repeticoes_depois_de_duas_recusas(self):
        self.assertEqual(montar_mochila([3, 5, 6, 2, 2], 7), [3, 2, 2])

    def test_aceita_os_itens_leves_depois_de_recusar_o_primeiro(self):
        self.assertEqual(montar_mochila([9, 2, 5, 1], 4), [2, 1])

    def test_aceita_pesos_zero_com_capacidade_zero(self):
        self.assertEqual(montar_mochila([0, 3, 0], 0), [0, 0])

    def test_devolve_nova_lista_na_ordem_quando_todos_cabem(self):
        pesos = [1, 3, 0]
        resultado = montar_mochila(pesos, 4)
        self.assertEqual(resultado, [1, 3, 0])
        self.assertIsNot(resultado, pesos)

    def test_devolve_lista_vazia_se_nenhum_peso_couber(self):
        self.assertEqual(montar_mochila([8, 4, 5], 3), [])

    def test_devolve_lista_vazia_para_entrada_vazia(self):
        pesos = []
        resultado = montar_mochila(pesos, 5)
        self.assertEqual(resultado, [])
        self.assertIsNot(resultado, pesos)

    def test_preserva_a_entrada(self):
        pesos = [5, 3, 4, 2, 1]
        montar_mochila(pesos, 6)
        self.assertEqual(pesos, [5, 3, 4, 2, 1])
