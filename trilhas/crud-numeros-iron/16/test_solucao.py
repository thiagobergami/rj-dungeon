import unittest

from solucao import excluir


class TestSolucao(unittest.TestCase):
    def test_ignora_indice_igual_ao_tamanho_e_exclui_no_inicio(self):
        numeros = [8, -2]
        self.assertIsNone(excluir(numeros, 2))
        self.assertEqual(numeros, [8, -2])
        self.assertIsNone(excluir(numeros, 0))
        self.assertEqual(numeros, [-2])

    def test_ignora_indice_negativo_ou_maior_que_o_tamanho(self):
        numeros = [7, 0]
        for indice in (-1, 9):
            with self.subTest(indice=indice):
                self.assertIsNone(excluir(numeros, indice))
                self.assertEqual(numeros, [7, 0])

    def test_preserva_lista_vazia(self):
        numeros = []
        self.assertIsNone(excluir(numeros, 0))
        self.assertEqual(numeros, [])

    def test_aceita_ultimo_indice(self):
        numeros = [3, 0, 3]
        self.assertIsNone(excluir(numeros, 2))
        self.assertEqual(numeros, [3, 0])
