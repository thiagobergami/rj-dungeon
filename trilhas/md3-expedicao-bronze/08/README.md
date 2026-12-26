# 08 · Visite uma sequência de salas

Antes de começar, relembre como o saldo da [questão 04](../04/README.md) e a vida da [questão 07](../07/README.md) passam de uma ação para a próxima.

Implemente `visitar_sequencia(estado, salas, visitar)`. O estado é a tupla `(vida, descanso, dinheiro, mochila)`, com os três números inteiros não negativos e a mochila no formato da questão 01. `salas` é uma lista com zero ou mais nomes de salas, na ordem em que devem ser visitadas.

A função recebida `visitar(estado, sala)` já resolve uma sala e devolve o estado atualizado. Use esse estado na próxima chamada. Conte cada chamada, incluindo a que zerar a vida, e pare antes de visitar outra sala se a vida estiver em zero. Devolva `(estado_final, quantidade_de_visitas)`.

Por exemplo, comece com `(5, 1, 2, [])` e as salas `["monstro", "descanso"]`. Suponha que `visitar` devolva `(4, 1, 6, [])` após o monstro. É esse estado que chegará à sala de descanso. Se a segunda chamada devolver `(7, 3, 6, [])`, o resultado será `((7, 3, 6, []), 2)`. Nos testes desta questão, a função recebida define os efeitos da simulação.

## Leitura

- Visitar os itens na ordem dada e manter o resultado entre as iterações. [Laços for](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements)
- Encerrar a sequência quando a vida chegar a zero. [Saída com break](https://docs.python.org/pt-br/3/tutorial/controlflow.html#break-and-continue-statements)

## Execute os testes

Edite o `solucao.py` desta questão. A partir da raiz do repositório, rode:

```sh
cd trilhas/md3-expedicao-bronze/08
python3 -m unittest -v
```
