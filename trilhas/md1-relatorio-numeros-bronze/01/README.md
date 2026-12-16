# 01 · Copie os números na ordem de entrada

Você vai retomar listas e `append`, praticados no [CRUD do Ferro](../../crud-numeros-iron/12/README.md).

A função `copiar_numeros(numeros)` recebe uma lista de inteiros, que pode estar vazia. Devolva uma nova lista com todos os valores na ordem em que aparecem, incluindo as repetições. A lista recebida deve conservar seus valores. Para uma entrada vazia, devolva uma nova lista vazia.

Por exemplo, `copiar_numeros([3, -1, 3])` devolve `[3, -1, 3]`. Cada ocorrência do `3` ganha sua própria posição na cópia. Para praticar o laço, comece com uma lista vazia e use `for` para acrescentar um número de cada vez.

Edite [solucao.py](solucao.py) e mantenha a assinatura da função.

## Execute os testes

A partir da pasta do repositório, entre na pasta da questão e rode os testes.

```bash
cd trilhas/md1-relatorio-numeros-bronze/01
python3 -m unittest -v
```

## Leitura

- [Percorrer os valores de uma lista com for](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements)
- [Acrescentar elementos ao fim de uma lista com append](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists)
- [Devolver a lista com return](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)
