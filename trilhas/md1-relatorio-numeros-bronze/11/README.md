# 11 — Conte os positivos e selecione acima do limite

**Pré-requisitos** — [04](../04/README.md), [06](../06/README.md) e [10](../10/README.md).

Implemente `contar_positivos_e_selecionar(numeros, limite)` em `solucao.py`.
A função recebe uma lista de inteiros, que pode estar vazia, e um limite
inteiro. Preserve a lista recebida.

Retorne a tupla `(quantidade_positivos, selecionados)`, nessa ordem.

1. Conte todas as ocorrências maiores que zero na lista inteira.
2. Devolva no segundo campo uma lista nova com os valores estritamente
   maiores que `limite`, na ordem original e com as repetições.

As duas regras são independentes. Para `[-3, -1, 0, 2, 2]` e limite
`-2`, retorne `(2, [-1, 0, 2, 2])`. O `-1` e o `0` entram na seleção.
Só os dois valores `2` contam como positivos.

Com a mesma lista e limite `3`, o resultado é `(2, [])`. Os dois
positivos continuam na contagem mesmo sem nenhum selecionado.
Para a lista vazia, retorne `(0, [])`.

## Leitura

- [Decidir quando executar uma ação com `if`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements).
- [Comparar valores com o operador `>`](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons).
- [Percorrer os itens de uma lista com `for`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements).
- [Acrescentar cada ocorrência ao fim de uma lista](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists).
- [Agrupar resultados em uma tupla e preservar a ordem dos campos](https://docs.python.org/pt-br/3/tutorial/datastructures.html#tuples-and-sequences).

## Testes

Edite `solucao.py` e, na pasta `trilhas/md1-relatorio-numeros-bronze/11`, execute

```bash
python3 -m unittest -v
```
