def montar_mochila(pesos, capacidade):
    nova_mochila = []
    for item in pesos:
        if item <= capacidade:
            nova_mochila = nova_mochila + [item]
            capacidade = capacidade - item


    return nova_mochila

#muito bom o exercicio pra eu entender que meu problema eh interpretacao
# maior parte do tempo estou tentando entender o que o enunciado quer
# eu escrevo o codigo e parece que nao vai
# a logica desse ultimo exercicio, segue primeiro com a lista vazia pois vamos fazer as mudancas e registrar nela
# o primeiro problema ja se resolve na condicao, se o peso, que no meu caso eh o item for menor ou igual a capacidade
# adiciona ele a mochila e depois desconta o spaco, faz as duas linhas  de adicionar o item e depois descontar da capacidade dentro do if
# pra que quando ele for iterar novamente, ja vai pro segundo item, ai cobre as outras restricoes seguintes
# e no final retorna a lista nova
