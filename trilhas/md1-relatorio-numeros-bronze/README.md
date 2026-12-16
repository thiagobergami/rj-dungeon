# MD1 · Relatório do CRUD de números · nível bronze

No [CRUD do Ferro](../crud-numeros-iron/README.md), você consultou e alterou números pela posição. Agora vai percorrer a lista inteira para responder três perguntas sobre os dados.

## Desafio final

Implemente `gerar_relatorio(numeros, limite)` em Python. A função recebe uma lista de inteiros, que pode estar vazia, e um limite inteiro. Ela devolve uma tupla com três resultados, nesta ordem.

| Resultado | Regra |
| --- | --- |
| Quantidade de positivos | Conte todos os números maiores que zero na lista original. |
| Números selecionados | Crie uma lista com os números estritamente maiores que o limite. Preserve a ordem e as repetições. |
| Soma dos selecionados | Some os números da seleção. Se ela estiver vazia, devolva `0` nessa posição da tupla. |

Com a lista `[-3, 5, 0, 2, 5, -1]` e limite `2`, o relatório é `(3, [5, 5], 10)`. O `2` entra na contagem de positivos. A seleção contém os dois `5`, que juntos somam `10`. A função preserva a lista original. Se o limite for negativo, a seleção pode incluir zero e números negativos.

## Como começar

Você precisa de Python 3 e de um editor de texto. Os testes usam o `unittest`, que já acompanha o Python. Abra a [questão 01](01/README.md) e execute os comandos abaixo a partir da raiz do repositório.

```sh
cd trilhas/md1-relatorio-numeros-bronze/01
python3 -m unittest -v
```

Na primeira execução, escolha um teste marcado com `FAIL`. Leia a regra correspondente no enunciado, edite `solucao.py` e rode o comando de teste novamente. Quando aparecer `OK`, siga para a próxima questão. Cada questão tem sua própria solução inicial e seus próprios testes.

## Percurso

São **12 questões**. As primeiras retomam listas e condições do Ferro e verificam se você já consegue percorrer todos os itens com `for`. Nas seguintes, você pratica manter valores entre as iterações e combinar resultados até montar o relatório.

| Questão | Pré-requisitos | O que você vai praticar |
| --- | --- | --- |
| [01 · Copiar os números](01/README.md) | Listas e `append` do Ferro | Percorrer a sequência inteira e acrescentar itens em ordem. |
| [02 · Comparar com um limite](02/README.md) | Condições do Ferro | Reconhecer quando um número é estritamente maior que o limite. |
| [03 · Contar os números](03/README.md) | 01 | Iniciar e incrementar o contador que depois vai registrar apenas os positivos. |
| [04 · Contar os positivos](04/README.md) | 02, 03 | Incrementar o contador só para números maiores que zero. |
| [05 · Contar acima do limite](05/README.md) | 02, 04 | Usar o limite recebido como condição em vez de uma constante. |
| [06 · Selecionar acima do limite](06/README.md) | 01, 05 | Guardar os números que passam no filtro, preservando ordem e repetições. |
| [07 · Somar os números](07/README.md) | 03 | Acrescentar o valor de cada item ao total acumulado. |
| [08 · Registrar as somas parciais](08/README.md) | 01, 07 | Praticar o uso de uma lista de saída e de um total no mesmo laço, como ao montar a seleção e calcular sua soma. |
| [09 · Somar acima do limite](09/README.md) | 06, 07 | Atualizar o total só com os valores selecionados. |
| [10 · Selecionar e somar](10/README.md) | 06, 08, 09 | Devolver a seleção e sua soma juntas em uma tupla. |
| [11 · Contar positivos e selecionar](11/README.md) | 04, 06, 10 | Aplicar as duas condições de forma independente e devolver os resultados juntos. |
| [12 · Gerar o relatório](12/README.md) | 10, 11 | Integrar a contagem, a seleção e a soma na ordem especificada. |

Depois de concluir o relatório, siga para o [MD2 · Mochila com capacidade limitada](../md2-mochila-bronze/README.md).
