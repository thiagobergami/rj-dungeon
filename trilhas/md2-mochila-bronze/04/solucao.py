def registrar_espacos(pesos, capacidade):
    nova_mochila = []
    for item in pesos:
        if item <= capacidade:
            capacidade = capacidade - item
        nova_mochila = nova_mochila + [capacidade]

    return nova_mochila




#lista nova para armazenar a capacidade
# se o peso for menor ou igual desconte
# se ultrapassar mantenha o espaco
# retonr uma lista com espaco livre depois de cada
# tentativa
#
