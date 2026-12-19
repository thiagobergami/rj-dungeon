def gerar_relatorio(numeros, limite):
    selecionados = []
    quantidade_positivos = 0
    soma_selecionados = 0
    for item in numeros:
        if item > 0:
            quantidade_positivos = quantidade_positivos + 1
        if item > limite:
            selecionados = selecionados + [item]
            soma_selecionados = soma_selecionados + item
    return (quantidade_positivos, selecionados, soma_selecionados)
 #no desafio final, faz a juncao do 10 e 11, onde eu abro 3 variaveis
 # crio uma lista vazia, comeco do zero a quantidade de positivos
 # e a soma selecionados, para item em numeros lista, eu vou iterar
 # com meu for loop i condicionar para as regras, retornando uma
 # alteracao nas variaveis criadas, e por final retornando tudo em uma tupla
