


def selecionar_e_somar(numeros, limite):
    nova_lista = []
    soma = 0

    for item in numeros:
        if item > limite:
            nova_lista = nova_lista + [item]
            soma = soma + item
    return (nova_lista, soma)
