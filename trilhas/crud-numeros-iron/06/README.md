# 06 · Leia o número na posição pedida

Conclua a [questão 05](../05/README.md) para praticar o índice zero.

A função `ler_indice(numeros, indice)` recebe uma lista de inteiros e um índice inteiro válido. Devolva o valor dessa posição e preserve a lista. Nesta questão, o índice vai de zero até a última posição da lista. Você pode usar o nome do parâmetro entre os colchetes para acessar a posição indicada.

Por exemplo, `ler_indice([2, 9, -4], 1)` devolve `9`. O índice `0` aponta para `2`, então o índice `1` aponta para o segundo valor.

Para conferir sua leitura, desenhe três casas para a lista `[8, 3, 8]` e numere-as a partir de zero. Qual valor está na casa de índice `2`?

Edite [solucao.py](solucao.py) e mantenha a assinatura da função.

## Execute os testes

A partir da pasta do repositório, execute as duas linhas abaixo. O comando `cd` entra na pasta desta questão.

```bash
cd trilhas/crud-numeros-iron/06
python3 -m unittest -v
```

## Leitura

- [Acesso a uma posição da lista por índice](https://docs.python.org/pt-br/3/tutorial/introduction.html#lists)
