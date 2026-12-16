# 08 · Registre as somas parciais

Pré-requisitos — [questão 01](../01/README.md) e [questão 07](../07/README.md).

A função `somas_parciais(numeros)` recebe uma lista de inteiros. Preserve a lista de entrada. Devolva uma nova lista com a soma acumulada após cada item, na ordem de entrada. Um item zero também gera um registro. Para uma entrada vazia, devolva uma lista vazia.

Em `[5, -3, 2]`, a primeira soma é `5`. Ao acrescentar `-3`, o total cai para `2`. O último item eleva a soma para `4`, e a resposta é `[5, 2, 4]`.

Edite [solucao.py](solucao.py) e mantenha a assinatura da função.

## Execute os testes

A partir da raiz do repositório, execute os dois comandos.

```bash
cd trilhas/md1-relatorio-numeros-bronze/08
python3 -m unittest -v
```

## Leitura

- [Faça operações com números inteiros](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers)
- [Acrescente itens a uma lista com append](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists)
