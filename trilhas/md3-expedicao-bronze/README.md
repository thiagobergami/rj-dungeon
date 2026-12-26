# MD3 · Expedição pela masmorra · nível bronze

Esta trilha encerra o Bronze. No [MD1](../md1-relatorio-numeros-bronze/README.md), você montou um relatório a partir de uma lista. No [MD2](../md2-mochila-bronze/README.md), o espaço livre mudou a cada item guardado. Agora, as escolhas do jogador mudam a vida, a mochila, o dinheiro e o descanso de uma partida.

## Desafio final

Monte um jogo de terminal em Python 3. O jogador começa com 6 de vida, 3 de descanso, 2 moedas e uma mochila vazia com capacidade 4. O menu oferece **explorar**, **ver estado** e **encerrar**.

| Ação | Regra |
| --- | --- |
| Ver estado | Mostre vida, itens e peso ocupado na mochila, dinheiro e descanso. Volte ao menu sem gastar recursos nem sortear sala. |
| Explorar | Sorteie uma sala entre monstro, vendedor e descanso. Antes de entrar, gaste 1 de descanso. Se o descanso já estiver em zero, gaste 1 de vida. Se esse custo zerar a vida, encerre a partida antes de entrar. |
| Enfrentar um monstro | Escolha atacar ou fugir a cada turno. O jogador tira 2 de vida do monstro, que começa com 3 e só revida se sobreviver. O revide tira 1 de vida. Vencer rende 4 moedas. Fugir termina o encontro com a vida atual. |
| Comprar de um vendedor | Escolha uma Tocha (peso 1, preço 2), uma Corda (peso 3, preço 3) ou sair. Quando houver espaço e dinheiro, guarde o item e pague. Uma recusa deixa dinheiro e mochila como estavam. Cada visita permite uma tentativa de compra. |
| Descansar | Recupere até 3 de vida, com máximo de 6, e volte a 3 de descanso. |
| Terminar a partida | Encerre ao resolver a quinta sala, chegar a zero de vida ou escolher encerrar. Se a vida zerar na quinta sala, o resultado é derrota. |

A sala pode se repetir. Cada item é uma tupla `(nome, peso, preco)`, e a mochila é uma lista na ordem das compras. Os testes da partida usam salas em ordem conhecida para conferir as decisões passo a passo.

## Como começar

Abra a [questão 01](01/README.md), edite o `solucao.py` dela e execute os testes com o `unittest` da biblioteca padrão. A partir da raiz do repositório, rode:

```sh
cd trilhas/md3-expedicao-bronze/01
python3 -m unittest -v
```

Escolha um teste marcado como `FAIL`, preveja o resultado da entrada e ajuste a sua função. Cada questão roda em sua própria pasta. Na última, as assinaturas das funções anteriores já estarão prontas para você reaproveitar o que escreveu.

## Percurso

São **10 questões**. Como você já praticou relatório e mochila no MD1 e no MD2, pode retomar esses conceitos em poucas etapas e dedicar as seguintes ao combate por turnos e ao menu.

| Questão | Pré-requisitos | O que você vai praticar |
| --- | --- | --- |
| [01 · Mostre o estado](01/README.md) | Listas do MD2 e tuplas do MD1 | Ler nomes da mochila e montar as quatro linhas da consulta. |
| [02 · Confira se o item cabe](02/README.md) | 01 e capacidade do MD2 | Somar os pesos e distinguir espaço livre de capacidade total. |
| [03 · Compre um item](03/README.md) | 02 | Conferir dinheiro e espaço antes de guardar o item e descontar o preço. |
| [04 · Pague o custo de explorar](04/README.md) | 03 | Atualizar o descanso ou a vida antes de entrar na sala. |
| [05 · Descanse](05/README.md) | 04 | Recuperar dois recursos respeitando seus máximos. |
| [06 · Resolva um ataque](06/README.md) | 05 | Aplicar o ataque e condicionar o revide à vida restante do monstro. |
| [07 · Conduza o combate](07/README.md) | 06 | Repetir turnos, parar ao fugir ou ao zerar uma vida e conceder a recompensa. |
| [08 · Visite uma sequência de salas](08/README.md) | 04, 05, 07 | Carregar o estado de uma visita para a próxima e parar se a vida zerar. |
| [09 · Interprete o menu](09/README.md) | 08 | Sortear apenas ao explorar e distinguir consulta, encerramento e opção inválida. |
| [10 · Jogue a expedição](10/README.md) | 01 a 09 | Integrar as regras, conferir uma partida controlada e jogar com salas sorteadas. |
