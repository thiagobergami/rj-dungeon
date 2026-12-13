# 17. Consultar depois de excluir

Antes de começar, faça as questões [11](../11/README.md) e [16](../16/README.md).

Implemente as duas funções e use a mesma lista em chamadas consecutivas. `excluir` remove o item na posição indicada da lista quando o índice é válido e sempre devolve `None`. `consultar` devolve o item que ocupa a posição no momento da chamada, ou `None` se o índice for inválido, e preserva a lista.

Receba índices inteiros e uma lista de inteiros, que pode estar vazia ou conter zero, negativos e repetidos. O intervalo válido começa em `0` e termina antes do tamanho atual da lista.

## Exemplo

Comece com `numeros = [12, 0, -5]`. Antes de executar, anote o resultado que você espera nas duas consultas depois da exclusão. Compare sua previsão com a tabela e rode os testes.

| Chamada | Retorno | Lista depois |
| --- | --- | --- |
| `excluir(numeros, 0)` | `None` | `[0, -5]` |
| `consultar(numeros, 0)` | `0` | `[0, -5]` |
| `consultar(numeros, 2)` | `None` | `[0, -5]` |

O `0` passa para o primeiro índice após a exclusão. A lista fica com dois itens, então o índice `2` deixa de existir.

Agora use a lista `[8, 3, 5]` que você obteve ao trocar o segundo `8` por `5`. Exclua o índice `1`. O que devem devolver as consultas aos índices `1` e `2`? Rabisque a lista depois da exclusão para conferir.

## Assinaturas

```python
excluir(numeros, indice)
consultar(numeros, indice)
```

## Leituras

- [Remover um item pelo índice e observar a lista resultante](https://docs.python.org/pt-br/3/tutorial/datastructures.html#the-del-statement)
- [Acessar e substituir itens pelo índice](https://docs.python.org/pt-br/3/tutorial/introduction.html#lists)
- [Obter o tamanho atual da lista com len](https://docs.python.org/pt-br/3/builtins/functions.html#len)
- [Executar uma ação apenas quando a condição é verdadeira](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
- [Combinar as duas comparações do intervalo](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
- [Devolver um valor e entender o retorno None](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)

## Como testar

Edite `solucao.py`. Na pasta `trilhas/crud-numeros-iron/17`, execute

```bash
python3 -m unittest -v
```
