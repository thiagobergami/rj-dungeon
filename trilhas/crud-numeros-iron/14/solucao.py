def atualizar(numeros, indice, valor):
    if 0 <= indice < len(numeros):
        numeros[indice] = valor
    else:
        return None


"""
Receba uma lista de inteiros, um índice inteiro e o inteiro a colocar naquela posição.
Se `0 <= indice < len(numeros)`, substitua o item na própria lista. Para qualquer outro índice,
preserve a lista. Devolva `None` em todos os casos. A lista pode estar vazia ou conter zero,
negativos e repetidos.
"""
