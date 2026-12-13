import unittest

from solucao import adicionar, consultar, atualizar, excluir


class TestSolucao(unittest.TestCase):
    def test_executa_as_quatro_operacoes_do_exemplo_na_mesma_lista(self):
        numeros = [3, -1]
        self.assertIsNone(adicionar(numeros, 3))
        self.assertEqual(numeros, [3, -1, 3])
        self.assertEqual(consultar(numeros, 1), -1)
        self.assertEqual(numeros, [3, -1, 3])
        self.assertIsNone(atualizar(numeros, 1, 0))
        self.assertEqual(numeros, [3, 0, 3])
        self.assertIsNone(excluir(numeros, 0))
        self.assertEqual(numeros, [0, 3])
        self.assertIsNone(consultar(numeros, 2))
        self.assertEqual(numeros, [0, 3])

    def test_usa_o_tamanho_atual_ao_esvaziar_e_repor(self):
        numeros = []
        self.assertIsNone(consultar(numeros, 0))
        self.assertIsNone(atualizar(numeros, 0, 29))
        self.assertIsNone(excluir(numeros, 0))
        self.assertEqual(numeros, [])
        self.assertIsNone(adicionar(numeros, 0))
        self.assertEqual(consultar(numeros, 0), 0)
        self.assertIsNone(atualizar(numeros, 0, -8))
        self.assertEqual(consultar(numeros, 0), -8)
        self.assertIsNone(excluir(numeros, 0))
        self.assertIsNone(consultar(numeros, 0))
        self.assertEqual(numeros, [])

    def test_preserva_lista_para_indices_invalidos(self):
        numeros = [40, 0, 40]
        for indice in (-1, 3, 14):
            with self.subTest(indice=indice):
                self.assertIsNone(consultar(numeros, indice))
                self.assertIsNone(atualizar(numeros, indice, -9))
                self.assertIsNone(excluir(numeros, indice))
                self.assertEqual(numeros, [40, 0, 40])

    def test_cada_chamada_usa_a_lista_recebida(self):
        primeira = [-4, 2]
        segunda = [5, 0]
        self.assertIsNone(adicionar(primeira, -4))
        self.assertIsNone(atualizar(segunda, 1, -5))
        self.assertIsNone(excluir(primeira, 2))
        self.assertEqual(consultar(segunda, 1), -5)
        self.assertEqual(primeira, [-4, 2])
        self.assertEqual(segunda, [5, -5])
