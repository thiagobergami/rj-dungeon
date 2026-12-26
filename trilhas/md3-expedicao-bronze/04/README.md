# 04 · Pague o custo de explorar

Antes de começar, relembre como a [questão 03](../03/README.md) devolve dois valores em uma tupla.

Implemente `pagar_exploracao(vida, descanso)`. A vida é um inteiro positivo e o descanso, um inteiro não negativo. Devolva `(vida_restante, descanso_restante)`.

Se houver descanso, gaste um ponto dele. Só gaste um ponto de vida quando o descanso **já estava** em zero. Nesse caso, o descanso fica em zero.

`pagar_exploracao(4, 1)` devolve `(4, 0)` porque o último ponto de descanso ainda paga a exploração. Se o jogador explorar novamente, `pagar_exploracao(4, 0)` devolve `(3, 0)`.

## Leitura

- Selecionar qual recurso gastar. [Condições com if e else](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
- Devolver e ler os dois saldos juntos. [Empacotamento e desempacotamento de tuplas](https://docs.python.org/pt-br/3/tutorial/datastructures.html#tuples-and-sequences)

## Execute os testes

Edite o `solucao.py` desta questão. A partir da raiz do repositório, rode:

```sh
cd trilhas/md3-expedicao-bronze/04
python3 -m unittest -v
```
