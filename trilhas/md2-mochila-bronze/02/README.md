# 02 · Tente guardar um item

Para praticar a comparação inclusiva antes de começar, resolva a [questão 01](../01/README.md).

Implemente `tentar_guardar(peso, livre)` para calcular quanto espaço sobra após tentar guardar um item. A função recebe dois inteiros não negativos. `peso` é o peso do item e `livre` é o espaço disponível antes da tentativa.

Devolva um inteiro com o espaço livre após a tentativa. Quando `peso` for menor ou igual a `livre`, desconte o peso. Quando o peso ultrapassar o espaço livre, devolva o espaço original.

- `tentar_guardar(3, 1)` devolve `1`. O item é pesado demais e o espaço disponível permanece igual.
- `tentar_guardar(1, 1)` devolve `0`. O item ocupa todo o espaço disponível.
- `tentar_guardar(2, 5)` devolve `3`. O item ocupa duas das cinco unidades disponíveis.

## Execute os testes

Edite `solucao.py` e mantenha a assinatura da função. A partir da raiz do repositório, execute os comandos abaixo.

```bash
cd trilhas/md2-mochila-bronze/02
python3 -m unittest -v
```

## Leitura

- [Comparar peso e espaço com `<=`](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
- [Escolher o resultado com `if`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
- [Subtrair números inteiros](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers)
