import unittest

from solucao import atualizar


class TestSolucao(unittest.TestCase):
    def test_ignora_negativo_e_aceita_ultimo_indice(self):
        numeros = [9, 2]
        self.assertIsNone(atualizar(numeros, -1, 6))
        self.assertEqual(numeros, [9, 2])
        self.assertIsNone(atualizar(numeros, 1, 0))
        self.assertEqual(numeros, [9, 0])

    def test_ignora_indice_igual_ou_maior_que_o_tamanho(self):
        numeros = [4, 8]
        for indice in (2, 8):
            with self.subTest(indice=indice):
                self.assertIsNone(atualizar(numeros, indice, 5))
                self.assertEqual(numeros, [4, 8])

    def test_preserva_lista_vazia(self):
        numeros = []
        self.assertIsNone(atualizar(numeros, 0, -5))
        self.assertEqual(numeros, [])

    def test_aceita_zero_como_indice(self):
        numeros = [5, 8, 5]
        self.assertIsNone(atualizar(numeros, 0, -8))
        self.assertEqual(numeros, [-8, 8, 5])
