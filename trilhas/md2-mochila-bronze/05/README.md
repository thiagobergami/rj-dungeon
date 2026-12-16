# 05 · Monte a mochila

Antes de começar, pratique a seleção em ordem na [questão 01](../01/README.md) e o acompanhamento do espaço livre após recusas na [questão 04](../04/README.md).

Implemente `montar_mochila(pesos, capacidade)` para devolver os pesos dos itens que entram na mochila. `pesos` é uma lista de inteiros não negativos, que pode estar vazia. `capacidade` é um inteiro não negativo.

Tente guardar os itens na ordem da lista. Comece com todo o espaço livre. Aceite o item quando seu peso for menor ou igual ao espaço livre e desconte esse peso antes da próxima tentativa. Se o item for pesado demais, recuse-o, conserve o espaço livre e siga para o próximo. Mesmo com espaço livre igual a zero, um item de peso zero cabe.

Devolva uma nova lista com os pesos aceitos na ordem da entrada, incluindo as repetições. Preserve a lista recebida. Se a entrada estiver vazia ou todos os itens forem recusados, devolva `[]`.

- `montar_mochila([4, 3, 1], 5)` devolve `[4, 1]`. Depois de guardar o item de peso `4`, sobra `1` unidade. O item de peso `3` é recusado e o último item ocupa a unidade restante.
- `montar_mochila([3, 5, 6, 2, 2], 7)` devolve `[3, 2, 2]`. Depois de guardar o item de peso `3`, sobram `4` unidades. Os pesos `5` e `6` são recusados. Os dois itens de peso `2` ocupam o espaço restante, um de cada vez.

## Execute os testes

Edite `solucao.py` e mantenha a assinatura da função. A partir da raiz do repositório, execute os comandos abaixo.

```bash
cd trilhas/md2-mochila-bronze/05
python3 -m unittest -v
```

## Leitura

- [Percorrer os itens na ordem da lista com `for`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements)
- [Comparar o peso com o espaço restante usando `<=`](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
- [Escolher quais itens aceitar com `if`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
- [Atualizar o espaço livre com subtração](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers)
- [Acrescentar à saída cada peso aceito com `append`](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists)
