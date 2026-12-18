def contar_acima_do_limite(numeros, limite):
    contador = 0
    for item in numeros:
        if item > limite:
            contador = contador + 1

    return contador

#recebe uma lista de inteiros e um limite inteiro
# conte quantos items sao estritamente maiores que o limite, cada occorencia de contagem vale uma unidade
# devolva a contagem como inteiro, mesmo esquema do contador inteiro e para uma lista vazia devolva 0, lembrando que o contador ja conta se tiver vazia
