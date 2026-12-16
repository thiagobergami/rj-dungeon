import unittest

from solucao import filtrar_pesos


class TestSolucao(unittest.TestCase):
    def test_inclui_o_peso_igual_a_capacidade_no_exemplo(self):
        self.assertEqual(filtrar_pesos([6, 5, 2], 5), [5, 2])

    def test_usa_capacidade_fixa_e_preserva_ordem_e_repeticoes(self):
        self.assertEqual(filtrar_pesos([3, 1, 7, 3, 2], 3), [3, 1, 3, 2])

    def test_inclui_zero_com_capacidade_zero(self):
        self.assertEqual(filtrar_pesos([1, 0, 2, 0], 0), [0, 0])

    def test_devolve_lista_vazia_se_nenhum_peso_couber(self):
        self.assertEqual(filtrar_pesos([4, 7, 3], 2), [])

    def test_devolve_lista_vazia_para_entrada_vazia(self):
        pesos = []
        resultado = filtrar_pesos(pesos, 5)
        self.assertEqual(resultado, [])
        self.assertIsNot(resultado, pesos)

    def test_preserva_a_entrada(self):
        pesos = [4, 1, 3, 3]
        filtrar_pesos(pesos, 3)
        self.assertEqual(pesos, [4, 1, 3, 3])
