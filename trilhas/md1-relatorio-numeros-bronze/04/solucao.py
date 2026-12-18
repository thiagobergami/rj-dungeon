def contar_positivos(numeros):
    contador = 0
    for item in numeros:
        if item > 0:
            contador = contador + 1
    return contador







#recebe uma lista de inteiros e devolve um inteiro com a quantidade de elementos estritamentos maiores que zero
# conte cada ocorrencia positiva mesmo que se o valor se repita
# se a lista tiver vazia retorne 0
