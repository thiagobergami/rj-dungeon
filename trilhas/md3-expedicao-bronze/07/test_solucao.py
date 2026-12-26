import unittest

from solucao import combater


def escolhas(*turnos):
    fila = iter(turnos)

    def escolher_acao(vida, vida_monstro):
        return next(fila)

    return escolher_acao


class TestCombate(unittest.TestCase):
    def test_vitoria_em_dois_turnos_rende_quatro_moedas(self):
        self.assertEqual(combater(8, 3, escolhas("atacar", "atacar")), (7, 4))

    def test_fuga_no_primeiro_turno_preserva_a_vida(self):
        self.assertEqual(combater(5, 3, escolhas("fugir")), (5, 0))

    def test_fuga_preserva_o_dano_recebido_no_turno_anterior(self):
        self.assertEqual(combater(5, 4, escolhas("atacar", "fugir")), (4, 0))

    def test_para_ao_perder_a_ultima_vida(self):
        self.assertEqual(combater(1, 4, escolhas("atacar")), (0, 0))

    def test_entrega_a_vida_atual_ao_pedir_a_proxima_acao(self):
        vidas = []

        def escolher_acao(vida, vida_monstro):
            vidas.append((vida, vida_monstro))
            return "atacar"

        combater(8, 3, escolher_acao)
        self.assertEqual(vidas, [(8, 3), (7, 1)])
