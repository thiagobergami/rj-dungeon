# MD2 · Mochila com capacidade limitada · nível bronze

No [MD1 · Relatório de números](../md1-relatorio-numeros-bronze/README.md), você usou um limite fixo para selecionar números e calculou somas parciais. Agora, o espaço livre muda a cada item guardado e determina se o próximo cabe. São cinco questões que partem do filtro que você já praticou e chegam à seleção com espaço variável.

## Desafio final

Implemente `montar_mochila(pesos, capacidade)` em Python. A função recebe uma lista de pesos inteiros não negativos e uma capacidade inteira não negativa. A lista pode estar vazia.

1. Comece com todo o espaço disponível e examine os pesos na ordem recebida.
2. Se o peso couber no espaço livre, guarde-o e desconte seu peso. Um item que ocupa exatamente o espaço livre também cabe.
3. Se o item for pesado demais, preserve o espaço livre e prossiga para o próximo.
4. Devolva uma lista nova com os pesos guardados, na ordem de entrada e com as repetições aceitas. Preserve a lista recebida.

Com capacidade `5` e pesos `[4, 3, 1]`, o resultado é `[4, 1]`. O primeiro item deixa `1` de espaço, o `3` é recusado e o último item ocupa o espaço restante.

## Como começar

Você precisa de Python 3 e de um editor de texto. Abra a [questão 01](01/README.md) e execute os comandos abaixo a partir da raiz do repositório.

```sh
cd trilhas/md2-mochila-bronze/01
python3 -m unittest -v
```

Na primeira execução, escolha um teste marcado com `FAIL` e leia a regra correspondente no enunciado. Edite `solucao.py` e execute os testes novamente. Quando aparecer `OK`, siga para a próxima questão. Cada questão tem seu próprio arquivo de solução inicial e seus próprios testes.

## Percurso

| Questão | Pré-requisitos | O que você vai praticar |
| --- | --- | --- |
| [01 · Filtre os pesos pela capacidade](01/README.md) | Filtro e listas do MD1 | Comparar cada peso com a capacidade inicial e incluir os pesos iguais ao limite. |
| [02 · Tente guardar um item](02/README.md) | 01 | Descontar o peso aceito e manter o espaço livre na recusa. |
| [03 · Registre o espaço livre após cada item](03/README.md) | 02 e somas parciais do MD1 | Levar o espaço restante de uma iteração para a seguinte. |
| [04 · Registre o espaço livre após cada tentativa](04/README.md) | 02, 03 | Registrar o espaço após aceitar ou recusar um item e seguir até o fim da lista. |
| [05 · Monte a mochila](05/README.md) | 01, 04 | Construir a lista com os pesos aceitos usando o espaço livre que muda durante o laço. |

Depois de montar a mochila, siga para a [MD3 · Expedição pela masmorra](../md3-expedicao-bronze/README.md).
