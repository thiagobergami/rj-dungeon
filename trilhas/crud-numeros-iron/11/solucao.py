def consultar(numeros, indice):
    if indice in range(len(numeros)):
        return numeros[indice]
    else:
        return None






"""
A funcao recebe uma lista de inteiros
se a posicao existir retorne o inteiro guardado nela, ou seja, o elemento guardado nela
retorne None se ela estiver fora dos limites da lista
A consulta
preserva o conteúdo e a ordem da lista recebida
"""
