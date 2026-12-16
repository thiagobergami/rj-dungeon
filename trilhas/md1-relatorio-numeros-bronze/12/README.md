# 12 — Gere o relatório do CRUD de números

**Pré-requisitos** — [10](../10/README.md) e [11](../11/README.md).

Implemente `gerar_relatorio(numeros, limite)` em `solucao.py`.
A função recebe uma lista de inteiros, que pode estar vazia, e um limite
inteiro. Preserve a lista recebida.

Retorne a tupla `(quantidade_positivos, selecionados, soma_selecionados)`
com os campos nesta ordem.

1. Quantidade de valores maiores que zero em toda a entrada.
2. Lista nova com os valores estritamente maiores que `limite`, na ordem
   original e com todas as repetições.
3. Soma dos valores selecionados, ou `0` se a seleção estiver vazia.

A contagem independe do limite. Para `[-3, 5, 0, 2, 5, -1]` e limite
`2`, retorne `(3, [5, 5], 10)`. O `2` é positivo e igual ao limite,
então só os dois valores `5` entram na seleção e na soma.

Com limite negativo, até zero e números negativos podem entrar na
seleção sem aumentar a contagem de positivos. Para a lista vazia,
retorne `(0, [], 0)`.

## Leitura

- [Agrupar resultados em uma tupla e preservar a ordem dos campos](https://docs.python.org/pt-br/3/tutorial/datastructures.html#tuples-and-sequences).
- [Percorrer os itens de uma lista com `for`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements).
- [Aplicar condições com `if`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements).
- [Comparar valores com o operador `>`](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons).
- [Acrescentar cada ocorrência ao fim de uma lista](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists).
- [Somar números inteiros](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers).

## Testes

Edite `solucao.py` e, na pasta `trilhas/md1-relatorio-numeros-bronze/12`, execute

```bash
python3 -m unittest -v
```
