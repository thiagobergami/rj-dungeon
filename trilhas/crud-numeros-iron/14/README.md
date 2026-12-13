# 14. Atualizar com proteção de índice

Antes de começar, faça as questões [10](../10/README.md) e [13](../13/README.md).

Receba uma lista de inteiros, um índice inteiro e o inteiro a colocar naquela posição. Se `0 <= indice < len(numeros)`, substitua o item na própria lista. Para qualquer outro índice, preserve a lista. Devolva `None` em todos os casos. A lista pode estar vazia ou conter zero, negativos e repetidos.

## Exemplo

Com `numeros = [9, 2]`, `atualizar(numeros, -1, 6)` devolve `None` e a lista continua `[9, 2]`. O índice `-1` é inválido neste exercício. Uma chamada seguinte a `atualizar(numeros, 1, 0)` também devolve `None` e deixa a mesma lista como `[9, 0]`.

## Assinaturas

```python
atualizar(numeros, indice, valor)
```

## Leituras

- [Acessar e substituir itens pelo índice](https://docs.python.org/pt-br/3/tutorial/introduction.html#lists)
- [Executar uma ação apenas quando a condição é verdadeira](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
- [Obter o tamanho atual da lista com len](https://docs.python.org/pt-br/3/builtins/functions.html#len)
- [Combinar as duas comparações do intervalo](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
- [Devolver um valor e entender o retorno None](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)

## Como testar

Edite `solucao.py`. Na pasta `trilhas/crud-numeros-iron/14`, execute

```bash
python3 -m unittest -v
```
