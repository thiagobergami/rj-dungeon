# 05 · Descanse

Antes de começar, acompanhe como os dois recursos mudam na [questão 04](../04/README.md).

Implemente `descansar(vida, descanso, vida_maxima, descanso_maximo)`. Os quatro valores são inteiros. A vida vai de `1` até `vida_maxima`, e o descanso vai de `0` até `descanso_maximo`. Devolva `(vida_recuperada, descanso_recarregado)`.

Recupere até três pontos de vida, respeitando o máximo recebido, e encha a barra de descanso. Com `descansar(4, 1, 8, 3)`, o jogador sai com `(7, 3)`. Com vida `7` e os mesmos limites, ele sai com `(8, 3)`, pois só faltava um ponto de vida.

## Leitura

- Usar o menor valor entre a vida após a cura e a vida máxima. [Função min](https://docs.python.org/pt-br/3/library/functions.html#min)
- Devolver os recursos atualizados em posições conhecidas. [Tuplas](https://docs.python.org/pt-br/3/tutorial/datastructures.html#tuples-and-sequences)

## Execute os testes

Edite o `solucao.py` desta questão. A partir da raiz do repositório, rode:

```sh
cd trilhas/md3-expedicao-bronze/05
python3 -m unittest -v
```
