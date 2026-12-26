import unittest

from solucao import jogar


class TestExpedicao(unittest.TestCase):
    def partida(self, entradas, salas):
        respostas = iter(entradas)
        sorteios = iter(salas)
        mensagens = []

        def ler(pergunta):
            return next(respostas)

        def escolher(opcoes):
            sala = next(sorteios)
            self.assertIn(sala, opcoes)
            return sala

        return jogar(ler, mensagens.append, escolher), mensagens

    def test_vitoria_compra_consulta_e_recusa_por_peso(self):
        resultado, mensagens = self.partida(
            ["1", "1", "1", "1", "2", "2", "1", "2", "2", "3"],
            ["monstro", "vendedor", "vendedor"],
        )
        self.assertEqual(resultado, ("encerrada", 3, (5, 0, 3, [("Corda", 3, 3)])))
        self.assertIn("Vida: 5\nMochila: Corda (3/4)\nDinheiro: 3\nDescanso: 1", mensagens)
        self.assertIn("Vida: 5\nMochila: Corda (3/4)\nDinheiro: 3\nDescanso: 0", mensagens)

    def test_vendedor_informa_se_cada_tentativa_foi_aceita(self):
        _, mensagens = self.partida(
            ["1", "1", "1", "1", "2", "1", "2", "3"], ["monstro", "vendedor", "vendedor"]
        )
        self.assertIn("Item guardado.", mensagens)
        self.assertIn("Compra recusada.", mensagens)

    def test_consulta_e_opcao_invalida_preservam_o_estado_inicial(self):
        resultado, mensagens = self.partida(["2", "?", "3"], [])
        self.assertEqual(resultado, ("encerrada", 0, (6, 3, 2, [])))
        self.assertIn("Vida: 6\nMochila: vazia (0/4)\nDinheiro: 2\nDescanso: 3", mensagens)
        self.assertIn("Opção inválida.", mensagens)
        self.assertIn("Partida encerrada.", mensagens)

    def test_conclui_cinco_salas_sem_pedir_uma_sexta_acao(self):
        resultado, mensagens = self.partida(["1"] * 5, ["descanso"] * 5)
        self.assertEqual(resultado, ("concluida", 5, (6, 3, 2, [])))
        self.assertIn("Expedição concluída.", mensagens)

    def test_descanso_recupera_vida_perdida_e_fuga_nao_rende_moedas(self):
        resultado, _ = self.partida(
            ["1", "1", "2", "1", "3"], ["monstro", "descanso"]
        )
        self.assertEqual(resultado, ("encerrada", 2, (6, 3, 2, [])))

    def test_deixar_vendedor_preserva_mochila_e_dinheiro(self):
        resultado, _ = self.partida(["1", "0", "3"], ["vendedor"])
        self.assertEqual(resultado, ("encerrada", 1, (6, 2, 2, [])))

    def test_derrota_na_quinta_sala_tem_prioridade(self):
        resultado, mensagens = self.partida(
            ["1", "1", "1"] * 3 + ["1", "0", "1", "1"],
            ["monstro"] * 3 + ["vendedor", "monstro"],
        )
        self.assertEqual(resultado, ("derrota", 5, (0, 0, 14, [])))
        self.assertIn("Você foi derrotado.", mensagens)

    def test_custo_fatal_impede_entrada_na_sala_de_descanso(self):
        resultado, _ = self.partida(
            ["1", "1", "1"] * 4 + ["1"], ["monstro"] * 4 + ["descanso"]
        )
        self.assertEqual(resultado, ("derrota", 4, (0, 0, 18, [])))
