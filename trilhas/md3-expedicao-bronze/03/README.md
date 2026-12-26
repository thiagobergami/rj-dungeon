# 03 · Compre um item

Antes de começar, pratique `peso_mochila` e `item_cabe` na [questão 02](../02/README.md). Você pode copiar essas funções para o arquivo desta questão.

Implemente `comprar_item(mochila, dinheiro, item, capacidade)`. Use o formato `(nome, peso, preco)` e o mesmo domínio de pesos e capacidade da questão 02. O dinheiro é um inteiro não negativo.

Devolva `(mochila_resultante, dinheiro_restante)`. Se houver espaço e dinheiro suficientes, acrescente o item ao fim de uma nova lista e desconte o preço. Aceite tanto dinheiro quanto espaço exatos. Se faltar qualquer um dos dois, devolva os valores que recebeu. Em todos os casos, preserve a lista de entrada.

Com mochila `[("Corda", 3, 3)]`, dinheiro `2` e capacidade `4`, comprar `("Tocha", 1, 2)` devolve `([("Corda", 3, 3), ("Tocha", 1, 2)], 0)`. Tentar guardar outra Corda com dinheiro `5` deixa apenas a primeira Corda na mochila e mantém as cinco moedas.

## Leitura

- Conferir espaço e dinheiro antes de comprar. [Condições com if](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements) · [Expressões booleanas](https://docs.python.org/pt-br/3/reference/expressions.html#boolean-operations)
- Acrescentar o item a uma cópia da lista e devolver os dois resultados. [Métodos de listas](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists) · [Retorno de uma função](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)

## Execute os testes

Edite o `solucao.py` desta questão. A partir da raiz do repositório, rode:

```sh
cd trilhas/md3-expedicao-bronze/03
python3 -m unittest -v
```
