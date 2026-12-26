# 09 · Interprete o menu

Antes de começar, use a [questão 08](../08/README.md) para praticar chamadas a uma função recebida como parâmetro.

Implemente `interpretar_menu(opcao, escolher)`. `opcao` é uma string. Devolva uma tupla segundo a tabela.

| Opção | Retorno |
| --- | --- |
| `"1"` | `("explorar", sala)` |
| `"2"` | `("estado", None)` |
| `"3"` | `("encerrar", None)` |
| Qualquer outra string | `("invalida", None)` |

Só para `"1"`, chame `escolher` uma vez com uma sequência que tenha `"monstro"`, `"vendedor"` e `"descanso"`, cada tipo uma vez. O valor devolvido pela função é a sala da tupla de retorno. Na partida real, você vai passar `random.choice` como `escolher`. Os testes passam uma função com resultado fixo.

Se `escolher` devolver `"vendedor"`, digitar `"1"` produz `("explorar", "vendedor")`. Digitar `"2"` produz `("estado", None)` sem chamar a função de sorteio.

## Leitura

- Usar opções de texto para selecionar um ramo. [Condições com if, elif e else](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)
- Sortear um elemento de uma sequência. [Função random.choice](https://docs.python.org/pt-br/3/library/random.html#random.choice)

## Execute os testes

Edite o `solucao.py` desta questão. A partir da raiz do repositório, rode:

```sh
cd trilhas/md3-expedicao-bronze/09
python3 -m unittest -v
```
