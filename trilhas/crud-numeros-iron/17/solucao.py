def excluir(numeros, indice):
    if 0 <= indice < len(numeros):
        numeros.pop(indice)
    else:
        return None


def consultar(numeros, indice):
    if indice in range(len(numeros)):
        return numeros[indice]
    else:
        return None
