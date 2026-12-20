def espacos_livres(pesos, capacidade):
    nova_lista = []
    for item in pesos:
        if item <= capacidade:
            capacidade = capacidade - item
            nova_lista = nova_lista + [capacidade]
    return nova_lista
#essa questao ela precisa de uma lista nova pra poder jogar nela
# os valores da capacidad alterados depois da condicao
# a condicao precisa pssar do item dentro da mochila ser menor ou
# igual a capacidade da mochila
# se passar vai ser a capacidade subtraida pelo item, dai vc
# pode criar uma nova lista com a capacidade alterada
