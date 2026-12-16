# 03 · Conte os números da lista

Conclua a [questão 01](../01/README.md) para praticar como percorrer uma lista.

A função `contar_numeros(numeros)` recebe uma lista de inteiros e devolve um inteiro com a quantidade de elementos. Cada ocorrência vale uma unidade, inclusive zero e valores repetidos. A lista recebida deve conservar seus valores. Uma lista vazia tem zero elementos.

Por exemplo, `contar_numeros([3, -1, 3])` devolve `3`. Os dois valores `3` ocupam posições distintas e o `-1` também conta. Para praticar o laço, experimente começar com um contador igual a zero e acrescentar uma unidade a cada elemento.

Edite [solucao.py](solucao.py) e mantenha a assinatura da função.

## Execute os testes

A partir da pasta do repositório, entre na pasta da questão e rode os testes.

```bash
cd trilhas/md1-relatorio-numeros-bronze/03
python3 -m unittest -v
```

## Leitura

- [Percorrer uma lista com for](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements)
- [Somar inteiros e atribuir o resultado ao contador](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers)
