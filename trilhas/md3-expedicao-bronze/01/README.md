# 01 · Mostre o estado

Antes de começar, relembre como percorrer uma lista e acessar um elemento em uma posição. No [MD1](../../md1-relatorio-numeros-bronze/README.md), você já devolveu vários resultados juntos.

Implemente `descrever_estado(vida, mochila, dinheiro, descanso, peso, capacidade)`. A função recebe inteiros não negativos e uma lista de itens no formato `(nome, peso_do_item, preco)`. O parâmetro `peso` já traz o total ocupado na mochila, entre zero e a capacidade.

Devolva um texto com quatro linhas na ordem do exemplo, sem uma quebra de linha depois da última. Mostre só os nomes dos itens, separados por vírgula e espaço, na ordem das compras e com as repetições. Para uma lista vazia, use `vazia` no lugar dos nomes.

Com `descrever_estado(7, [("Corda", 3, 3)], 3, 1, 3, 4)`, a Corda ocupa três das quatro unidades. O texto devolvido é:

```text
Vida: 7
Mochila: Corda (3/4)
Dinheiro: 3
Descanso: 1
```

## Leitura

- Separar o nome, o peso e o preço da tupla. [Tuplas e desempacotamento](https://docs.python.org/pt-br/3/tutorial/datastructures.html#tuples-and-sequences)
- Montar o texto com os valores e juntar os nomes. [Strings formatadas](https://docs.python.org/pt-br/3/tutorial/inputoutput.html#formatted-string-literals) · [Separadores com join](https://docs.python.org/pt-br/3/library/stdtypes.html#str.join)

## Execute os testes

Edite o `solucao.py` desta questão. A partir da raiz do repositório, rode:

```sh
cd trilhas/md3-expedicao-bronze/01
python3 -m unittest -v
```
