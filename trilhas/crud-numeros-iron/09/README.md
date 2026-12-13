# 09 — Verifique o limite superior dos índices

**Pré-requisitos** — [06 — Acessar um elemento pelo índice](../06/README.md) e [07 — Contar os elementos de uma lista](../07/README.md).

Implemente `indice_alem_da_lista(numeros, indice)` em `solucao.py`.
`numeros` é uma lista de inteiros, que pode estar vazia. `indice` é um
inteiro. Retorne `True` quando o índice for igual ou maior que o tamanho da
lista e `False` quando for menor.

Na lista `[7, 2, 7]`, o tamanho é 3 e as posições são 0, 1 e 2.
`indice_alem_da_lista([7, 2, 7], 3)` retorna `True` e
`indice_alem_da_lista([7, 2, 7], 2)` retorna `False`.
`indice_alem_da_lista([], 0)` retorna `True` porque o tamanho da lista vazia é
zero. Para um índice negativo, esta verificação do limite superior retorna
`False`.

## Leituras

- Obter o número de elementos na lista. [Função len na documentação do Python](https://docs.python.org/pt-br/3/library/functions.html#len).
- Incluir a igualdade ao verificar se um índice alcançou ou ultrapassou o limite. [Operador >= na seção Comparações](https://docs.python.org/pt-br/3/library/stdtypes.html#comparisons).

## Testes

Edite `solucao.py` e, na pasta `trilhas/crud-numeros-iron/09`, execute

```bash
python3 -m unittest -v
```
