# 05 · Conte os números acima do limite

Pré-requisitos — [questão 02](../02/README.md) e [questão 04](../04/README.md).

A função `contar_acima_do_limite(numeros, limite)` recebe uma lista de inteiros e um limite inteiro. Preserve a lista de entrada. Conte quantos itens são estritamente maiores que o limite. Cada ocorrência vale uma unidade. Devolva a contagem como um inteiro. Para uma lista vazia, devolva `0`.

Com `[-3, 0, -1, 2]` e limite `-1`, a resposta é `2`. Tanto `0` quanto `2` superam o limite, e o próprio `-1` fica de fora.

Edite [solucao.py](solucao.py) e mantenha a assinatura da função.

## Execute os testes

A partir da raiz do repositório, execute os dois comandos.

```bash
cd trilhas/md1-relatorio-numeros-bronze/05
python3 -m unittest -v
```

## Leitura

- [Percorra os itens com for](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements)
- [Compare valores com os operadores de ordem](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
- [Use uma condição para atualizar o contador](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
