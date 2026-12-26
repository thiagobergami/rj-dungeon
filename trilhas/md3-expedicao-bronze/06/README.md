# 06 · Resolva um ataque

Antes de começar, relembre como a [questão 05](../05/README.md) aplica um limite a um valor que muda.

Implemente `atacar(vida, vida_monstro)`. As duas vidas são inteiros positivos no início do turno. Devolva `(vida_do_jogador, vida_do_monstro)` ao fim desse ataque.

1. Tire dois pontos de vida do monstro. O mínimo é zero.
2. Se o monstro ainda tiver vida, ele revida e tira um ponto de vida do jogador.

Com `atacar(8, 3)`, o monstro fica com um ponto e revida. O resultado é `(7, 1)`. Com `atacar(8, 2)`, o primeiro ataque já zera a vida do monstro, e o resultado é `(8, 0)`.

## Leitura

- Aplicar um dano com limite inferior. [Função max](https://docs.python.org/pt-br/3/library/functions.html#max)
- Testar a vida do monstro depois do ataque do jogador. [Condições com if](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)

## Execute os testes

Edite o `solucao.py` desta questão. A partir da raiz do repositório, rode:

```sh
cd trilhas/md3-expedicao-bronze/06
python3 -m unittest -v
```
