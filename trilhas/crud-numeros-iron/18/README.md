# 18. CRUD de inteiros na mesma lista

Antes de começar, faça as questões [12](../12/README.md), [14](../14/README.md) e [17](../17/README.md).

Implemente as quatro operações. Cada uma deve trabalhar com a lista recebida na chamada. Sempre avalie o índice usando o tamanho atual da lista. Um índice válido é um inteiro de `0` até `len(numeros) - 1`. Todos os valores são inteiros e a lista aceita zero, negativos e repetidos. Uma lista vazia aceita adições e tem zero índices válidos.

| Operação | Efeito na lista recebida | Retorno |
| --- | --- | --- |
| `adicionar` | Acrescenta o valor no fim | `None` |
| `consultar` | Preserva a lista | Valor na posição válida, ou `None` |
| `atualizar` | Substitui o valor na posição válida e preserva a lista quando o índice é inválido | `None` |
| `excluir` | Remove o item da posição válida e preserva a lista quando o índice é inválido | `None` |

## Exemplo

Comece com `numeros = [3, -1]` e faça todas as chamadas na mesma lista.

| Chamada | Retorno | Lista depois |
| --- | --- | --- |
| `adicionar(numeros, 3)` | `None` | `[3, -1, 3]` |
| `consultar(numeros, 1)` | `-1` | `[3, -1, 3]` |
| `atualizar(numeros, 1, 0)` | `None` | `[3, 0, 3]` |
| `excluir(numeros, 0)` | `None` | `[0, 3]` |
| `consultar(numeros, 2)` | `None` | `[0, 3]` |

O primeiro `3` é excluído, e o último continua na lista. Os itens restantes passam para os índices `0` e `1`, então a última consulta devolve `None`.

## Assinaturas

```python
adicionar(numeros, valor)
consultar(numeros, indice)
atualizar(numeros, indice, valor)
excluir(numeros, indice)
```

## Leituras

- [Acrescentar um item no fim da lista com append](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists)
- [Acessar e substituir itens pelo índice](https://docs.python.org/pt-br/3/tutorial/introduction.html#lists)
- [Remover um item pelo índice e observar a lista resultante](https://docs.python.org/pt-br/3/tutorial/datastructures.html#the-del-statement)
- [Obter o tamanho atual da lista com len](https://docs.python.org/pt-br/3/builtins/functions.html#len)
- [Executar uma ação apenas quando a condição é verdadeira](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
- [Combinar as duas comparações do intervalo](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
- [Devolver um valor e entender o retorno None](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)

## Como testar

Edite `solucao.py`. Na pasta `trilhas/crud-numeros-iron/18`, execute

```bash
python3 -m unittest -v
```
