def somar_acima_do_limite(numeros, limite):
    ocorrencia = 0

    for item in numeros:
        if item > limite:
            ocorrencia = ocorrencia + item
    return ocorrencia


#recebe uma lista de inteiros que pode estar vazia, e um limite inteiro
# retornar a soma dos valores maiores que o limite
# cada occorencia entra na soma
# se nenhum valor entrar retorna 0
