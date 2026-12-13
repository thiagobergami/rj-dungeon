# 16. Excluir com proteção de índice

Antes de começar, faça as questões [10](../10/README.md) e [15](../15/README.md).

Remova um item da própria lista apenas se `0 <= indice < len(numeros)`. Se o índice estiver fora desse intervalo, preserve a lista. Devolva `None` em todos os casos.

Receba um índice inteiro e uma lista de inteiros, que pode estar vazia ou conter zero, negativos e repetidos.

## Exemplo

Com `numeros = [8, -2]`, `excluir(numeros, 2)` devolve `None` e mantém os dois itens, pois `2` é o tamanho da lista. Uma chamada seguinte a `excluir(numeros, 0)` devolve `None` e deixa `[-2]`.

## Assinaturas

```python
excluir(numeros, indice)
```

## Leituras

- [Remover um item pelo índice e observar a lista resultante](https://docs.python.org/pt-br/3/tutorial/datastructures.html#the-del-statement)
- [Executar uma ação apenas quando a condição é verdadeira](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
- [Obter o tamanho atual da lista com len](https://docs.python.org/pt-br/3/builtins/functions.html#len)
- [Combinar as duas comparações do intervalo](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
- [Devolver um valor e entender o retorno None](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)

## Como testar

Edite `solucao.py`. Na pasta `trilhas/crud-numeros-iron/16`, execute

```bash
python3 -m unittest -v
```
