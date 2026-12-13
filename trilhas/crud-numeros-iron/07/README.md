# 07 · Conte os números da lista

Conclua a [questão 06](../06/README.md) para praticar a relação entre índice e posição.

A função `contar_numeros(numeros)` recebe uma lista de inteiros, inclusive vazia, e devolve sua quantidade de elementos como um inteiro. Conte cada ocorrência dos valores repetidos. Preserve a lista.

Por exemplo, `contar_numeros([7, -2, 7])` devolve `3`, pois há três elementos. Como os índices começam em zero, as posições são `0`, `1` e `2`. O próprio tamanho, `3`, é o primeiro índice depois da última posição. Em uma lista vazia, o tamanho é `0` e nenhuma posição pode ser lida.

Edite [solucao.py](solucao.py) e mantenha a assinatura da função.

## Execute os testes

A partir da pasta do repositório, execute as duas linhas abaixo. O comando `cd` entra na pasta desta questão.

```bash
cd trilhas/crud-numeros-iron/07
python3 -m unittest -v
```

## Leitura

- [Função len para contar os elementos](https://docs.python.org/pt-br/3/builtins/functions.html#len)
- [Tamanho e índices em uma lista](https://docs.python.org/pt-br/3/tutorial/introduction.html#lists)
