# 04 · Conte os números positivos

Conclua as questões [02](../02/README.md) e [03](../03/README.md) para praticar comparações e contagem.

A função `contar_positivos(numeros)` recebe uma lista de inteiros e devolve um inteiro com a quantidade de elementos estritamente maiores que zero. Conte cada ocorrência positiva, mesmo quando um valor se repete. A lista recebida deve conservar seus valores. Se a lista estiver vazia ou sem positivos, devolva `0`.

Por exemplo, `contar_positivos([0, -2, 3, 3])` devolve `2`. As duas ocorrências de `3` atendem à condição e o contador avança duas vezes.

Edite [solucao.py](solucao.py) e mantenha a assinatura da função.

## Execute os testes

A partir da pasta do repositório, entre na pasta da questão e rode os testes.

```bash
cd trilhas/md1-relatorio-numeros-bronze/04
python3 -m unittest -v
```

## Leitura

- [Usar if para contar apenas quando a condição for verdadeira](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
- [Comparar um número com zero](https://docs.python.org/pt-br/3/reference/expressions.html#comparisons)
- [Percorrer os elementos para verificar cada ocorrência](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements)
