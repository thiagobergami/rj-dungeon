# 10 — Decida se uma posição existe

**Pré-requisitos** — [08 — Reconhecer um índice negativo](../08/README.md) e [09 — Verificar o limite superior](../09/README.md).

Implemente `posicao_existe(numeros, indice)` em `solucao.py`. A função
recebe uma lista de inteiros, que pode estar vazia, e um inteiro `indice`.
Retorne `True` se o índice for zero ou positivo e estiver abaixo do tamanho
da lista. Se qualquer condição falhar, retorne `False`.

Em `[8, -2, 0]`, os índices vão de 0 a 2.
`posicao_existe([8, -2, 0], 0)` retorna `True`.
`posicao_existe([8, -2, 0], -1)` e
`posicao_existe([8, -2, 0], 3)` retornam `False`. O primeiro fica antes da
posição inicial e o segundo alcança o tamanho. Em uma lista vazia, nenhuma
posição existe.

## Leitura

- Combinar duas condições que precisam ser verdadeiras juntas. [Operador and na seção Operações booleanas](https://docs.python.org/pt-br/3/library/stdtypes.html#boolean-operations-and-or-not).

## Testes

Edite `solucao.py` e, na pasta `trilhas/crud-numeros-iron/10`, execute

```bash
python3 -m unittest -v
```
