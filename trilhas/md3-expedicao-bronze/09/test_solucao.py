import unittest

from solucao import interpretar_menu


class TestMenu(unittest.TestCase):
    def test_explorar_sorteia_uma_vez_entre_os_tres_tipos(self):
        opcoes = []

        def escolher(salas):
            opcoes.append(tuple(salas))
            return "vendedor"

        self.assertEqual(interpretar_menu("1", escolher), ("explorar", "vendedor"))
        self.assertEqual(len(opcoes), 1)
        self.assertCountEqual(opcoes[0], ("monstro", "vendedor", "descanso"))

    def test_devolve_a_sala_escolhida_sem_fixar_um_tipo(self):
        self.assertEqual(
            interpretar_menu("1", lambda salas: "descanso"),
            ("explorar", "descanso"),
        )

    def test_consultar_encerrar_e_entrada_invalida_dispensam_sorteio(self):
        casos = [
            ("2", ("estado", None)),
            ("3", ("encerrar", None)),
            ("0", ("invalida", None)),
            ("abc", ("invalida", None)),
            ("", ("invalida", None)),
        ]
        for opcao, esperado in casos:
            with self.subTest(opcao=opcao):
                self.assertEqual(
                    interpretar_menu(opcao, lambda salas: self.fail("Sorteio inesperado")),
                    esperado,
                )
