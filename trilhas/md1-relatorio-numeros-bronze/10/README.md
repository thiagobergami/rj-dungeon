# 10 — Devolva a seleção e a soma

**Pré-requisitos** — [06](../06/README.md), [08](../08/README.md) e [09](../09/README.md).

Implemente `selecionar_e_somar(numeros, limite)` em `solucao.py`.
A função recebe uma lista de inteiros, que pode estar vazia, e um limite
inteiro. Preserve a lista recebida.

Retorne a tupla `(selecionados, soma)`. O primeiro elemento é uma lista
nova com os valores estritamente maiores que `limite`, na ordem em que
aparecem e com todas as repetições. O segundo é a soma dos itens dessa
lista. Sem valores selecionados, retorne `([], 0)`.

Para `[7, 2, 5, 7, -1]` e limite `2`, retorne `([7, 5, 7], 19)`.
O `2` fica de fora por ser igual ao limite. Os dois valores `7` aparecem
na seleção e contribuem para a soma `7 + 5 + 7`.

## Leitura

- [Agrupar resultados em uma tupla e preservar a ordem dos campos](https://docs.python.org/pt-br/3/tutorial/datastructures.html#tuples-and-sequences).
- [Acrescentar cada ocorrência ao fim de uma lista](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists).
- [Comparar valores com o operador `>`](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons).
- [Somar números inteiros](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers).

## Testes

Edite `solucao.py` e, na pasta `trilhas/md1-relatorio-numeros-bronze/10`, execute

```bash
python3 -m unittest -v
```
