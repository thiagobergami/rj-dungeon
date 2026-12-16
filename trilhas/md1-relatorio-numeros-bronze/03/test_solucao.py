import unittest

from solucao import contar_numeros


class TestSolucao(unittest.TestCase):
    def test_conta_as_tres_ocorrencias_do_exemplo(self):
        resultado = contar_numeros([3, -1, 3])

        self.assertEqual(resultado, 3)
        self.assertIs(type(resultado), int)

    def test_conta_zero_e_negativos_e_preserva_a_entrada(self):
        numeros = [0, -4, -4, 0]
        self.assertEqual(contar_numeros(numeros), 4)
        self.assertEqual(numeros, [0, -4, -4, 0])

    def test_conta_um_unico_elemento(self):
        resultado = contar_numeros([12])

        self.assertEqual(resultado, 1)
        self.assertIs(type(resultado), int)

    def test_devolve_zero_para_lista_vazia(self):
        resultado = contar_numeros([])

        self.assertEqual(resultado, 0)
        self.assertIs(type(resultado), int)
