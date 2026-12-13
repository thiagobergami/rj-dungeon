# 13. Atualizar um item

Antes de começar, faça as questões [06](../06/README.md) e [09](../09/README.md).

Substitua o item na posição `indice` pelo inteiro `valor`. Altere a própria lista recebida e devolva `None`. Preserve o tamanho, a ordem e os valores das outras posições.

`numeros` é uma lista de inteiros. O índice é inteiro e já vem no intervalo de `0` até `len(numeros) - 1`. A lista pode ter zero, negativos e valores repetidos.

## Exemplo

Com `numeros = [7, 3, 7]`, `atualizar(numeros, 2, -4)` devolve `None` e deixa a lista como `[7, 3, -4]`. O primeiro `7` continua na posição `0`. Apenas a posição `2` recebe o novo número.

Retome a lista `[8, 3, 8]`. Preveja como ela ficará ao atualizar o índice `2` para `5`. Qual dos dois valores `8` ficará na lista?

## Assinaturas

```python
atualizar(numeros, indice, valor)
```

## Leituras

- [Acessar e substituir itens pelo índice](https://docs.python.org/pt-br/3/tutorial/introduction.html#lists)
- [Devolver um valor e entender o retorno None](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)

## Como testar

Edite `solucao.py`. Na pasta `trilhas/crud-numeros-iron/13`, execute

```bash
python3 -m unittest -v
```
