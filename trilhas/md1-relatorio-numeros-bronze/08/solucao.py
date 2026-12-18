def somas_parciais(numeros):
    nova_lista = []
    contador = 0
    for item in numeros:
        contador = contador + item
        nova_lista.append(contador)
    return nova_lista
#essa reolucao eh a uniao de 2 que o contador inteiro eh adicionado a cada volta na nova lista, fazendo assim retornar a quantidade certa
