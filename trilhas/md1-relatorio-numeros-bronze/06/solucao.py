def selecionar_acima_do_limite(numeros, limite):
    nova_lista = []
    for item in numeros:
        if item > limite:
            nova_lista = nova_lista + [item]
            #nova_lista.append(item) # com ou sem append, so pra fixar como faz sem append
    return nova_lista

#mesmo que a anterior mas nesse caso o numero inteiro devolvido precisa checar nos maiores que o limite e dessa vez precisa ser uma devolucao de lista nova
#
#
