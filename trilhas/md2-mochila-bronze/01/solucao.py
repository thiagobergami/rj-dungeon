def filtrar_pesos(pesos, capacidade):
    nova_lista = []
    for item in pesos:
        if item <= capacidade:
            nova_lista = nova_lista + [item]
    return nova_lista
