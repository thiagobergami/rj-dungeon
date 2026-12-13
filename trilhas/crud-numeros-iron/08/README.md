# 08 — Reconheça um índice negativo

**Pré-requisito** — [06 — Acessar um elemento pelo índice](../06/README.md).

Implemente `indice_negativo(indice)` em `solucao.py`. A função recebe um
inteiro `indice` e retorna `True` quando ele é menor que zero e `False` quando
ele é zero ou positivo.

No cadastro, as posições começam em zero. Saber se o índice é negativo ajuda
a rejeitar posições abaixo dessa primeira posição.

`indice_negativo(-1)` retorna `True` porque `-1` é menor que zero.
`indice_negativo(0)` retorna `False` porque zero é a primeira posição possível.

## Leitura

- Reconhecer um número menor que zero com o operador `<`. [Comparações na documentação do Python](https://docs.python.org/pt-br/3/library/stdtypes.html#comparisons).

## Testes

Edite `solucao.py` e, na pasta `trilhas/crud-numeros-iron/08`, execute

```bash
python3 -m unittest -v
```
