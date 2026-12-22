def contar_positivos_e_selecionar(numeros, limite):
    selecionados = []
    quantidade_positivos = 0
    for item in numeros:
        if item > 0:
            quantidade_positivos = quantidade_positivos + 1
        if item > limite:
            selecionados = selecionados + [item]

    return (quantidade_positivos, selecionados)
