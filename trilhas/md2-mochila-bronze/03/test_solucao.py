import unittest

from solucao import espacos_livres


class TestSolucao(unittest.TestCase):
    def test_registra_os_saldos_ate_esgotar_a_capacidade(self):
        self.assertEqual(espacos_livres([4, 1], 5), [1, 0])

    def test_registra_saldos_acumulados_quando_sobra_espaco(self):
        self.assertEqual(espacos_livres([2, 1, 3], 9), [7, 6, 3])

    def test_registra_o_saldo_repetido_para_peso_zero(self):
        self.assertEqual(espacos_livres([0, 3, 0], 3), [3, 0, 0])

    def test_devolve_lista_vazia_para_entrada_vazia(self):
        pesos = []
        resultado = espacos_livres(pesos, 5)
        self.assertEqual(resultado, [])
        self.assertIsNot(resultado, pesos)

    def test_preserva_a_entrada(self):
        pesos = [3, 1, 2]
        espacos_livres(pesos, 8)
        self.assertEqual(pesos, [3, 1, 2])
