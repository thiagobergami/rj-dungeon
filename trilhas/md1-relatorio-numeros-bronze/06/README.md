# 06 · Selecione os números acima do limite

Pré-requisitos — [questão 01](../01/README.md) e [questão 05](../05/README.md).

A função `selecionar_acima_do_limite(numeros, limite)` recebe uma lista de inteiros, que pode estar vazia, e um limite inteiro. Preserve a lista de entrada. Devolva uma nova lista com os itens estritamente maiores que o limite. Mantenha a ordem de entrada e todas as repetições. Se nenhum item passar pelo filtro, devolva uma lista vazia.

Com `[5, 1, 4, 5, 3]` e limite `3`, a resposta é `[5, 4, 5]`. O segundo `5` aparece depois do `4`, e o valor igual ao limite fica de fora.

Edite [solucao.py](solucao.py) e mantenha a assinatura da função.

## Execute os testes

A partir da raiz do repositório, execute os dois comandos.

```bash
cd trilhas/md1-relatorio-numeros-bronze/06
python3 -m unittest -v
```

## Leitura

- [Acrescente itens a uma lista com append](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists)
- [Compare valores com os operadores de ordem](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
