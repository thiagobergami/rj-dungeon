# 02 · Confira se o item cabe

Antes de começar, pratique o formato de item da [questão 01](../01/README.md) e relembre o espaço livre do [MD2](../../md2-mochila-bronze/README.md).

Implemente duas funções para a mochila. Cada item é uma tupla `(nome, peso, preco)`. Peso e preço são inteiros não negativos, assim como a capacidade. A mochila pode estar vazia, pode ter itens repetidos e começa dentro da capacidade.

- `peso_mochila(mochila)` soma o peso de cada item e devolve `0` para a lista vazia.
- `item_cabe(mochila, item, capacidade)` devolve `True` se o novo item puder ser guardado ou `False` caso contrário. Aceite pesos iguais ao espaço livre. Preserve a mochila recebida.

Com `[("Corda", 3, 3)]` e capacidade `4`, sobra uma unidade. Uma Tocha de peso `1` cabe exatamente. Outra Corda de peso `3` excederia o espaço livre.

## Leitura

- Percorrer os itens e acumular o peso. [Laços for](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements) · [Operações com números](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers)
- Comparar peso e espaço livre, incluindo a igualdade. [Operadores de comparação](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)

## Execute os testes

Edite o `solucao.py` desta questão. A partir da raiz do repositório, rode:

```sh
cd trilhas/md3-expedicao-bronze/02
python3 -m unittest -v
```
