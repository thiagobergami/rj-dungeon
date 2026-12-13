def adicionar(numeros, valor):
    numeros.append(valor)

    return None


def consultar(numeros, indice):
    if  indice in range(len(numeros)):
        return numeros[indice]
    else:
        return None


def atualizar(numeros, indice, valor):
    if 0 <= indice < len(numeros):
         numeros[indice] = valor
    else:
        return None


def excluir(numeros, indice):
    if  indice in range(len(numeros)):
        numeros.pop(indice)
    else:
        return None
