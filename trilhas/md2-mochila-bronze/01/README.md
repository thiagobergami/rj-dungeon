# 01 · Filtre os pesos pela capacidade

Como pré-requisito, pratique a seleção de valores em uma lista no [Relatório de números, questão 06](../../md1-relatorio-numeros-bronze/06/README.md).

Implemente `filtrar_pesos(pesos, capacidade)` para descobrir quais itens cabem sozinhos na mochila. Compare cada peso com a mesma capacidade e selecione os pesos menores ou iguais a ela.

`pesos` é uma lista de inteiros não negativos, que pode estar vazia. `capacidade` é um inteiro não negativo. Devolva uma nova lista com os pesos selecionados na ordem em que aparecem, incluindo as repetições. Preserve a lista recebida. Para a entrada vazia, devolva `[]`.

`filtrar_pesos([6, 5, 2], 5)` devolve `[5, 2]`. O peso `6` ultrapassa a capacidade. O peso `5` é igual ao limite e entra na seleção. O peso `2` também entra, pois cada comparação usa a capacidade `5`.

## Execute os testes

Edite `solucao.py` e mantenha a assinatura da função. A partir da raiz do repositório, execute os comandos abaixo.

```bash
cd trilhas/md2-mochila-bronze/01
python3 -m unittest -v
```

## Leitura

- [Percorrer uma lista em ordem com `for`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements)
- [Comparar peso e capacidade com `<=`](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
- [Escolher quais itens incluir com `if`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
- [Acrescentar os pesos selecionados com `append`](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists)
