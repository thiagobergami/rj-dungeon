# 04 · Registre o espaço livre após cada tentativa

Antes de começar, pratique a decisão de guardar um item na [questão 02](../02/README.md) e o registro do espaço livre na [questão 03](../03/README.md).

Implemente `registrar_espacos(pesos, capacidade)` para acompanhar o espaço livre enquanto tenta guardar os itens. `pesos` é uma lista de inteiros não negativos, que pode estar vazia. `capacidade` é um inteiro não negativo.

Comece com o espaço livre igual à capacidade. Tente guardar cada item na ordem de entrada. Se o peso for menor ou igual ao espaço livre, desconte-o. Se o peso ultrapassar esse espaço, mantenha o valor atual e siga para o próximo item. Devolva uma nova lista com o espaço livre depois de cada tentativa, inclusive quando o item for recusado. Preserve a lista recebida. Para a entrada vazia, devolva `[]`.

`registrar_espacos([4, 3, 1], 5)` devolve `[1, 1, 0]`. O primeiro item deixa `1` unidade livre. O item de peso `3` é recusado e o espaço livre continua em `1`. O último item ocupa essa unidade.

## Execute os testes

Edite `solucao.py` e mantenha a assinatura da função. A partir da raiz do repositório, execute os comandos abaixo.

```bash
cd trilhas/md2-mochila-bronze/04
python3 -m unittest -v
```

## Leitura

- [Visitar todos os itens com `for`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements)
- [Comparar peso e espaço com `<=`](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
- [Atualizar o espaço conforme a condição com `if`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
- [Descontar o peso aceito usando subtração](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers)
- [Registrar cada tentativa com `append`](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists)
