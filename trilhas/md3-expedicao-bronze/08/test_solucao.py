import unittest

from solucao import visitar_sequencia


def visitar(estado, sala):
    vida, descanso, dinheiro, mochila = estado
    if sala == "monstro":
        if vida == 1:
            return (0, descanso, dinheiro, mochila)
        return (vida - 1, descanso, dinheiro + 4, mochila)
    return (min(vida + 3, 8), 3, dinheiro, mochila)


class TestSequencia(unittest.TestCase):
    def test_cada_sala_recebe_o_estado_deixado_pela_anterior(self):
        self.assertEqual(
            visitar_sequencia((5, 1, 2, []), ["monstro", "descanso"], visitar),
            ((7, 3, 6, []), 2),
        )

    def test_ordem_das_salas_pode_mudar_o_resultado(self):
        self.assertEqual(
            visitar_sequencia((7, 1, 2, []), ["descanso", "monstro"], visitar),
            ((7, 3, 6, []), 2),
        )
        self.assertEqual(
            visitar_sequencia((7, 1, 2, []), ["monstro", "descanso"], visitar),
            ((8, 3, 6, []), 2),
        )

    def test_para_ao_zerar_a_vida_mesmo_que_a_proxima_sala_cure(self):
        self.assertEqual(
            visitar_sequencia((1, 0, 2, []), ["monstro", "descanso"], visitar),
            ((0, 0, 2, []), 1),
        )

    def test_lista_vazia_preserva_estado_e_contagem_zero(self):
        self.assertEqual(visitar_sequencia((4, 2, 7, []), [], visitar), ((4, 2, 7, []), 0))

    def test_vida_inicial_zero_impede_primeira_visita(self):
        self.assertEqual(
            visitar_sequencia((0, 0, 7, []), ["descanso"], visitar),
            ((0, 0, 7, []), 0),
        )
