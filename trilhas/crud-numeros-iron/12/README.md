# 12 — Adicione um número ao fim da lista

**Pré-requisitos** — [03 — Criar uma lista vazia](../03/README.md) e [04 — Criar uma lista de inteiros](../04/README.md).

Implemente `adicionar(numeros, valor)` em `solucao.py`. `numeros` é uma
lista de inteiros, que pode estar vazia, e `valor` é um inteiro. Adicione
`valor` ao fim da lista recebida, preservando os itens já presentes e sua
ordem. Aceite zero, números negativos e valores repetidos. A função retorna
`None`.

Começando com `numeros = [7, 0]`, chame `adicionar(numeros, -4)` para
deixar a lista como `[7, 0, -4]`. Depois chame `adicionar(numeros, 7)` na
mesma lista para obter `[7, 0, -4, 7]`. Cada chamada acrescenta um item e
essa alteração aparece na variável `numeros` do código que chamou a função.

## Leitura

- Acrescentar um item ao fim da própria lista. A seção também explica o retorno `None` de métodos que apenas alteram a lista. [Método append no tutorial do Python](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists).

## Testes

Edite `solucao.py` e, na pasta `trilhas/crud-numeros-iron/12`, execute

```bash
python3 -m unittest -v
```
