# 02 · Guarde um inteiro em uma variável

Conclua a [questão 01](../01/README.md) para praticar como editar o arquivo e devolver um resultado.

A função `guardar_numero(numero)` recebe um inteiro. Guarde o valor recebido em uma variável chamada `guardado` e devolva o valor dessa variável. Ela deve funcionar com inteiros positivos, zero e negativos. Em uma atribuição, o nome que recebe o valor fica à esquerda do sinal `=`.

Por exemplo, `guardar_numero(-8)` devolve `-8`. Nessa chamada, `numero` vale `-8`. Depois da atribuição, `guardado` também vale `-8`.

Edite [solucao.py](solucao.py) e mantenha a assinatura da função.

## Execute os testes

A partir da pasta do repositório, execute as duas linhas abaixo. O comando `cd` entra na pasta desta questão.

```bash
cd trilhas/crud-numeros-iron/02
python3 -m unittest -v
```

## Leitura

- [Atribuição com o sinal de igual na seção sobre números](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers)
- [Parâmetros e retorno de funções](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)
