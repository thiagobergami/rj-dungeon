# 07 · Conduza o combate

Antes de começar, resolva a [questão 06](../06/README.md). Você pode reaproveitar a sua função `atacar` no arquivo desta questão.

Implemente `combater(vida, vida_monstro, escolher_acao)`. As vidas são inteiros positivos no início. A cada turno, chame `escolher_acao(vida, vida_monstro)` com as vidas **daquele momento**. Essa função já é recebida como parâmetro e sempre devolve `"atacar"` ou `"fugir"`.

- Se o jogador atacar, aplique um turno da questão 06 antes de pedir a próxima ação.
- Se fugir, termine o combate com a vida que restou.
- Quando uma das vidas zerar, encerre sem pedir outra ação.

Devolva `(vida_restante, moedas_ganhas)`. Vencer rende quatro moedas. Fugir ou perder rende zero.

Com o código abaixo, o primeiro ataque deixa o jogador com sete pontos e o monstro com um. O segundo vence o combate. O resultado é `(7, 4)`.

```python
def sempre_atacar(vida, vida_monstro):
    return "atacar"

combater(8, 3, sempre_atacar)
```

## Leitura

- Passar uma função pelo nome e chamá-la para pedir a ação. [Definição e nomes de funções](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)
- Repetir turnos enquanto a partida de combate estiver em andamento. [Primeiros passos com while](https://docs.python.org/pt-br/3/tutorial/introduction.html#first-steps-towards-programming) · [Saída com break](https://docs.python.org/pt-br/3/tutorial/controlflow.html#break-and-continue-statements)

## Execute os testes

Edite o `solucao.py` desta questão. A partir da raiz do repositório, rode:

```sh
cd trilhas/md3-expedicao-bronze/07
python3 -m unittest -v
```
