import unittest

from solucao import contar_positivos


class TestSolucao(unittest.TestCase):
    def test_conta_os_dois_positivos_do_exemplo(self):
        resultado = contar_positivos([0, -2, 3, 3])

        self.assertEqual(resultado, 2)
        self.assertIs(type(resultado), int)

    def test_conta_positivos_em_toda_a_lista_e_preserva_a_entrada(self):
        numeros = [7, 0, -2, 1, -3, 7]
        self.assertEqual(contar_positivos(numeros), 3)
        self.assertEqual(numeros, [7, 0, -2, 1, -3, 7])

    def test_devolve_zero_quando_ha_apenas_zeros_e_negativos(self):
        resultado = contar_positivos([-11, 0, -2, 0])

        self.assertEqual(resultado, 0)
        self.assertIs(type(resultado), int)

    def test_devolve_zero_para_lista_vazia(self):
        self.assertEqual(contar_positivos([]), 0)
