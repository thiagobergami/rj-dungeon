def excluir(numeros, indice):
    if 0 <= indice < len(numeros):
        numeros.pop(indice)
    else:
        return None

"""
Remova um item da própria lista apenas se `0 <= indice < len(numeros)`.
Se o índice estiver fora desse intervalo, preserve a lista. Devolva `None` em todos os casos.
"""
