# 11 — Consulte um número pela posição

**Pré-requisitos** — [06 — Acessar um elemento pelo índice](../06/README.md) e [10 — Decidir se uma posição existe](../10/README.md).

Implemente `consultar(numeros, indice)` em `solucao.py`. A função recebe
uma lista de inteiros, que pode conter zero, negativos e repetições, e um
inteiro `indice`. Se a posição existir, retorne o inteiro guardado nela.
Retorne `None` se a posição estiver fora dos limites da lista. A consulta
preserva o conteúdo e a ordem da lista recebida.

Em `[8, 0, -2]`, a posição 1 guarda o número zero. Por isso
`consultar([8, 0, -2], 1)` retorna `0`. Para essa mesma lista, os índices
`-1` e `3` retornam `None`. Em uma lista vazia, qualquer índice retorna
`None`.

## Leituras

- Escolher o que fazer em função de uma condição. [Instruções if no tutorial do Python](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements).
- Ler um item pela posição sem remover ou substituir o valor. [Indexação na seção Listas](https://docs.python.org/pt-br/3/tutorial/introduction.html#lists).
- Representar a ausência de um valor. [Constante None na documentação do Python](https://docs.python.org/pt-br/3/library/constants.html#None).

## Testes

Edite `solucao.py` e, na pasta `trilhas/crud-numeros-iron/11`, execute

```bash
python3 -m unittest -v
```
