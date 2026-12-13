import unittest

from solucao import criar_lista


class TestSolucao(unittest.TestCase):
    def test_devolve_uma_lista_vazia(self):
        self.assertEqual(criar_lista(), [])

    def test_cada_chamada_cria_uma_lista_independente(self):
        primeira = criar_lista()
        segunda = criar_lista()
        self.assertIsNot(primeira, segunda)
