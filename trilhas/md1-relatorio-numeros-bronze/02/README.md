# 02 · Compare um número com o limite

Você vai retomar a comparação de inteiros, praticada no [CRUD do Ferro](../../crud-numeros-iron/09/README.md).

A função `esta_acima_do_limite(numero, limite)` recebe dois inteiros. Devolva o booleano `True` se `numero` for estritamente maior que `limite` e `False` nos demais casos. Ambos os argumentos aceitam valores negativos, positivos e zero.

Por exemplo, `esta_acima_do_limite(4, 4)` devolve `False`. Como os dois valores são iguais, o número fica no próprio limite.

Edite [solucao.py](solucao.py) e mantenha a assinatura da função.

## Execute os testes

A partir da pasta do repositório, entre na pasta da questão e rode os testes.

```bash
cd trilhas/md1-relatorio-numeros-bronze/02
python3 -m unittest -v
```

## Leitura

- [Comparar valores com o operador maior que](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
- [Receber parâmetros e retornar o resultado de uma função](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)
