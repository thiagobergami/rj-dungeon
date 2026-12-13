# 01 · Troque o número e rode o primeiro teste

Você pode começar aqui mesmo que nunca tenha programado. Precisa de Python 3, um editor de texto e um terminal aberto na pasta do repositório.

A função `numero_inicial()` recebe zero argumentos. Ela deve devolver o inteiro `7`. No arquivo [solucao.py](solucao.py), a linha `return 0` contém o literal `0`, um número escrito diretamente no código. Troque apenas esse número por `7` e salve o arquivo. Mantenha os espaços antes de `return`.

Quando o teste chama `numero_inicial()`, o valor que vem depois de `return` é o resultado da chamada. Com o arquivo inicial, o resultado é `0`. Depois da troca, deve ser `7`.

## Execute os testes

A partir da pasta do repositório, execute as duas linhas abaixo. O comando `cd` entra na pasta desta questão.

```bash
cd trilhas/crud-numeros-iron/01
python3 -m unittest -v
```

Rode os testes antes de editar para ver `FAIL`, que indica que o resultado atual difere do esperado. Em seguida, salve sua edição de `solucao.py` e repita apenas o comando do Python no mesmo terminal. Quando aparecer `OK`, o teste passou.

## Leitura

- [Números inteiros](https://docs.python.org/pt-br/3/tutorial/introduction.html#numbers)
- [Definindo funções e devolvendo um resultado com return](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)
- [Executando testes pela linha de comando](https://docs.python.org/pt-br/3/library/unittest.html#command-line-interface)
