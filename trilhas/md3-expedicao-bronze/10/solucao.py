from random import choice


VIDA_MAXIMA = 6
DESCANSO_MAXIMO = 3
DINHEIRO_INICIAL = 2
CAPACIDADE = 4
VIDA_MONSTRO = 3
LIMITE_SALAS = 5
CATALOGO = [("Tocha", 1, 2), ("Corda", 3, 3)]

MENU = "\n1. Explorar\n2. Ver estado\n3. Encerrar\n> "


def ler_opcao(ler, mostrar, pergunta, aceitas):
    opcao = ler(pergunta)
    while opcao not in aceitas:
        mostrar("Opção inválida.")
        opcao = ler(pergunta)
    return opcao


def escolher_item(ler, mostrar):
    mostrar("Vendedor")
    for numero, (nome, peso, preco) in enumerate(CATALOGO, start=1):
        mostrar(f"{numero}. {nome} (peso {peso}, preço {preco})")
    opcao = ler_opcao(ler, mostrar, "0. Sair da loja\n> ", ("0", "1", "2"))
    if opcao == "0":
        return None
    return CATALOGO[int(opcao) - 1]


def preparar_combate(ler, mostrar):
    def escolher_acao(vida, vida_monstro):
        mostrar(f"Sua vida: {vida} | Vida do monstro: {vida_monstro}")
        opcao = ler_opcao(ler, mostrar, "1. Atacar\n2. Fugir\n> ", ("1", "2"))
        if opcao == "1":
            return "atacar"
        return "fugir"

    return escolher_acao


# Reaproveite aqui as funções que você completou nas questões anteriores.
def descrever_estado(vida, mochila, dinheiro, descanso, peso, capacidade):
    pass


def peso_mochila(mochila):
    pass


def item_cabe(mochila, item, capacidade):
    pass


def comprar_item(mochila, dinheiro, item, capacidade):
    pass


def pagar_exploracao(vida, descanso):
    pass


def descansar(vida, descanso, vida_maxima, descanso_maximo):
    pass


def atacar(vida, vida_monstro):
    pass


def combater(vida, vida_monstro, escolher_acao):
    pass


def interpretar_menu(opcao, escolher):
    pass


def resolver_sala(estado, sala, ler, mostrar):
    pass


def jogar(ler, mostrar, escolher):
    pass


if __name__ == "__main__":
    jogar(input, print, choice)
