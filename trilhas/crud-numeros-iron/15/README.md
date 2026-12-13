# 15. Excluir um item pelo índice

Antes de começar, faça as questões [06](../06/README.md) e [09](../09/README.md).

Remova o item da posição `indice` na própria lista e devolva `None`. Os elementos à direita passam uma posição para a esquerda e mantêm a ordem entre si.

`numeros` é uma lista de inteiros que pode ter zero, negativos e repetidos. O índice é inteiro e já vem no intervalo de `0` até `len(numeros) - 1`.

## Exemplo

Com `numeros = [4, 1, 4, 9]`, `excluir(numeros, 2)` devolve `None` e a lista passa a ser `[4, 1, 9]`. O primeiro `4` fica na posição `0`, e o `9` passa da posição `3` para a posição `2`.

## Assinaturas

```python
excluir(numeros, indice)
```

## Leituras

- [Remover um item pelo índice e observar a lista resultante](https://docs.python.org/pt-br/3/tutorial/datastructures.html#the-del-statement)
- [Devolver um valor e entender o retorno None](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)

## Como testar

Edite `solucao.py`. Na pasta `trilhas/crud-numeros-iron/15`, execute

```bash
python3 -m unittest -v
```
