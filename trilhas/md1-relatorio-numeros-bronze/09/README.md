# 09 — Some os números acima do limite

**Pré-requisitos** — [06](../06/README.md) e [07](../07/README.md).

Implemente `somar_acima_do_limite(numeros, limite)` em `solucao.py`.
A função recebe uma lista de inteiros, que pode estar vazia, e um limite
inteiro. Preserve a lista recebida.

Retorne a soma dos valores estritamente maiores que `limite`. Cada
ocorrência entra na soma. Se um número ficar de fora, continue examinando
os seguintes. Se nenhum valor entrar na soma, retorne `0`.

Para `[-4, -2, -2, 1, -3]` e limite `-3`, o resultado é `-3`.
Os dois valores `-2` e o `1` passam pelo filtro. O último item fica
de fora porque é igual ao limite. A soma é `-2 + (-2) + 1`.

## Leitura

- [Decidir quando executar uma ação com `if`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements).
- [Comparar valores com o operador `>`](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons).
- [Somar números inteiros](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers).

## Testes

Edite `solucao.py` e, na pasta `trilhas/md1-relatorio-numeros-bronze/09`, execute

```bash
python3 -m unittest -v
```
