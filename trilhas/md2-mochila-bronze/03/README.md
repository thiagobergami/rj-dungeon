# 03 · Registre o espaço livre após cada item

Antes de começar, pratique o desconto do peso de um item e o registro de resultados parciais na [questão 02](../02/README.md) e no [Relatório de números, questão 08](../../md1-relatorio-numeros-bronze/08/README.md).

Implemente `espacos_livres(pesos, capacidade)` para acompanhar o espaço livre enquanto guarda todos os itens. `pesos` é uma lista de inteiros não negativos, que pode estar vazia. `capacidade` é um inteiro não negativo. A soma dos pesos é menor ou igual à capacidade, então todos os itens cabem.

Devolva uma nova lista com o espaço livre depois de guardar cada item, na ordem da entrada. O primeiro desconto parte da capacidade. Os seguintes partem do espaço que sobrou após o item anterior. Preserve a lista recebida. Para a entrada vazia, devolva `[]`.

`espacos_livres([4, 1], 5)` devolve `[1, 0]`. Sobra `1` unidade depois de guardar o primeiro item. O segundo item ocupa essa unidade.

## Execute os testes

Edite `solucao.py` e mantenha a assinatura da função. A partir da raiz do repositório, execute os comandos abaixo.

```bash
cd trilhas/md2-mochila-bronze/03
python3 -m unittest -v
```

## Leitura

- [Percorrer os pesos com `for`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements)
- [Calcular quanto sobra com subtração](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers)
- [Registrar cada espaço livre com `append`](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists)
