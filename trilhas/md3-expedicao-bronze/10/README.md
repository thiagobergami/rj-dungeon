# 10 · Jogue a expedição

Abra as [regras da expedição](../README.md). No `solucao.py` desta pasta, você pode reaproveitar as funções das questões 01 a 07 e 09. Use a questão 08 para lembrar como carregar o estado de uma sala para a próxima. Nesta questão, o menu fica entre uma exploração e outra.

## Resolva uma sala e volte ao menu

Implemente `resolver_sala(estado, sala, ler, mostrar)`. Ela recebe `(vida, descanso, dinheiro, mochila)` com o custo de explorar já pago e a vida ainda positiva. Devolva um estado no mesmo formato depois de aplicar o encontro.

- No monstro, informe a chegada e use `combater` com uma vida de monstro igual a `VIDA_MONSTRO`. A função pronta `preparar_combate(ler, mostrar)` entrega a função de escolher ações. Acrescente as moedas ganhas ao saldo.
- No vendedor, use `escolher_item(ler, mostrar)` para exibir o catálogo e ler uma escolha. Zero devolve `None` e encerra a visita. Para um item escolhido, use `comprar_item` e mostre `Item guardado.` ou `Compra recusada.`. Compare o número de itens antes e depois da tentativa para saber se a compra aconteceu.
- Na sala de descanso, informe o que encontrou e aplique `descansar` com os máximos do jogo.

Implemente `jogar(ler, mostrar, escolher)`. As três funções recebidas leem uma resposta, mostram um texto por chamada e escolhem uma sala. Na execução de terminal, o arquivo já chama `jogar(input, print, choice)`.

1. Comece com o estado inicial descrito no índice e zero salas visitadas. Leia o menu com `ler(MENU)` e use `interpretar_menu`.
2. Para ver o estado, chame `mostrar` com as quatro linhas da questão 01 juntas em um texto. Para uma opção inválida, mostre `Opção inválida.`. Nos dois casos, volte ao menu.
3. Ao explorar, aplique `pagar_exploracao` antes de entrar. Se ainda houver vida, conte a sala e resolva o encontro. Se a vida zerar no custo, encerre sem contar essa sala. Uma sala em que o jogador é derrotado em combate conta como visitada.
4. Devolva `(motivo, salas_visitadas, estado_final)`. Se a vida zerou, use `"derrota"` e mostre `Você foi derrotado.`. Se resolveu cinco salas com vida, use `"concluida"` e mostre `Expedição concluída.`. Se escolheu encerrar, use `"encerrada"` e mostre `Partida encerrada.`.

**Uma pista para o laço.** Inicialize o estado e a contagem antes do `while`. A cada volta, leia uma opção. Use `continue` depois de mostrar o estado ou avisar que a opção é inválida, e `break` quando o jogador escolher encerrar. Assim, só o caminho de explorar chega à parte que atualiza o estado e a contagem.

## Confira uma partida

Suponha que saiam, em ordem, **monstro, vendedor, vendedor**. Ataque duas vezes no monstro, compre uma Corda, consulte o estado, tente comprar outra Corda e consulte de novo. Por fim, escolha encerrar. O jogador tem dinheiro para a segunda Corda, mas ela excederia a capacidade. A primeira consulta mostra um ponto de descanso. A segunda mostra zero, com a mesma mochila e o mesmo dinheiro.

```text
Vida: 5
Mochila: Corda (3/4)
Dinheiro: 3
Descanso: 0
```

O retorno esperado é `("encerrada", 3, (5, 0, 3, [("Corda", 3, 3)]))`.

## Leitura

- Ler escolhas do terminal e mostrar o estado. [Função input](https://docs.python.org/pt-br/3/library/functions.html#input) · [Função print](https://docs.python.org/pt-br/3/library/functions.html#print)
- Manter o menu ativo enquanto houver vida e salas a visitar. [Laços while](https://docs.python.org/pt-br/3/tutorial/introduction.html#first-steps-towards-programming) · [Retornar ao início com continue](https://docs.python.org/pt-br/3/tutorial/controlflow.html#break-and-continue-statements)
- Testar a mesma partida com salas fixas e depois jogar com sorteio. [Chamar funções](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions) · [Função random.choice](https://docs.python.org/pt-br/3/library/random.html#random.choice)

## Execute os testes

Edite o `solucao.py` desta questão. A partir da raiz do repositório, rode:

```sh
cd trilhas/md3-expedicao-bronze/10
python3 -m unittest -v
```

Depois que os testes passarem, rode `python3 solucao.py` na mesma pasta e complete uma partida. Experimente consultar o estado antes e depois de visitar uma sala.
