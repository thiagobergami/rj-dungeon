# RJ Dungeon

Trilhas de programação para RJ praticar um desafio em etapas. Cada questão traz uma tarefa, material de estudo e testes que ele pode rodar enquanto programa.

## Trilhas disponíveis

| Nível | Trilha | O que você vai praticar |
| --- | --- | --- |
| Iron | [CRUD de números](trilhas/crud-numeros-iron/README.md) | Consultar e alterar números em uma lista. |
| Bronze · MD1 | [Relatório de números](trilhas/md1-relatorio-numeros-bronze/README.md) | Contar, filtrar e somar números usando laços e condições. |
| Bronze · MD2 | [Mochila com capacidade limitada](trilhas/md2-mochila-bronze/README.md) | Atualizar o espaço livre e usá-lo para decidir se o próximo item cabe. |
| Bronze · MD3 | [Expedição pela masmorra](trilhas/md3-expedicao-bronze/README.md) | Acompanhar vida, mochila, dinheiro e descanso num jogo de terminal com salas sorteadas. |

## Gerar uma trilha com o Codex

Abra este repositório e faça um pedido como este:

> $gerar-trilha — Nível bronze. Quero implementar uma mochila de RPG que recebe pesos em ordem, guarda cada item que ainda cabe e continua depois de recusar um item.

Informe **o nível** (o que RJ já consegue fazer sozinho) e **o desafio** (o que o programa deve fazer no final). Você também pode indicar a linguagem. O padrão é Python 3.

### Como o desafio vira uma sequência de questões

A skill parte das regras do desafio final e identifica o que RJ precisa praticar para combiná-las. Na mochila bronze, uma questão pode pedir que ele decida se um único peso cabe. Outra pede que atualize o espaço livre após guardar um item. Mais adiante, ele precisa continuar percorrendo a lista mesmo depois de recusar um peso. Na questão final, com capacidade 5 e pesos `[4, 3, 1]`, o resultado deve ser `[4, 1]`: guardar o 4 deixa espaço para o 1 que vem depois do 3.

Uma trilha costuma ter de 12 a 20 questões, incluindo a final. A quantidade varia conforme o desafio e o que RJ já domina. Cada enunciado traz um exemplo explicado e uma leitura específica para cada objetivo, em fontes como W3Schools, GeeksforGeeks ou a documentação da linguagem. Para conferir os testes, a skill os executa com o código inicial, com uma solução de referência e com uma alteração que introduz um erro conhecido.

## Qual nível escolher?

Leia a coluna do meio pensando no tema do desafio. Se RJ já usa `for` e `if` para percorrer uma lista, mas ainda se perde ao atualizar o saldo da mochila, **bronze** é um bom começo. Se ainda está aprendendo a executar o arquivo e devolver um valor, comece em **iron**. Os cargos indicados são referências pedagógicas do projeto.

| Nível | O que RJ já faz sozinho | Próximo passo típico |
| --- | --- | --- |
| **iron** · iniciante | Pode começar do zero. | Executar um programa, guardar um valor e tomar uma decisão com `if`. |
| **bronze** · laços e listas | Percorre uma lista com `for`, acessa elementos por índice e usa uma condição no laço. | Atualizar um contador ou saldo e construir uma lista de resultados em ordem. |
| **silver** · estagiário | Escreve funções com parâmetros e retorno e transforma listas seguindo uma regra. | Dividir uma tarefa em funções, agrupar itens em um dicionário e testar uma entrada vazia. |
| **gold** · júnior | Implementa uma funcionalidade pequena, escreve testes unitários e reproduz um defeito. | Definir entradas, saídas e erros de um módulo e testar se uma operação rejeitada preserva os dados. |
| **platinum** · pleno | Altera um componente com autonomia, testa a integração e estima o custo de percorrer os dados. | Escolher entre percorrer a coleção a cada consulta e manter um índice, justificando o custo de memória e atualização. |
| **emerald** · sênior | Transforma requisitos ambíguos em regras verificáveis e investiga falhas entre componentes. | Recuperar uma operação interrompida e testar se um reenvio pode causar um débito em duplicidade. |
| **diamond** · sênior em big tech | Mede gargalos e estima como tempo e memória crescem com o volume de dados. | Encontrar os dez maiores valores de um fluxo sob limites explícitos de memória e leitura. |
| **master** · tech lead | Define interfaces e identifica quem depende delas. | Planejar e testar uma migração por etapas, mantendo consumidores de versões diferentes em funcionamento. |
| **challenger** · referência aspiracional “Google” | Compara algoritmos e arquiteturas, quantifica custos e explica em quais condições uma solução funciona. | Combinar correção, escala e evolução do sistema e justificar as garantias escolhidas. |

Para ver exemplos de tarefas e como reconhecer o domínio de cada competência, consulte o [guia completo dos níveis](.agents/skills/gerar-trilha/references/niveis.md).

## Como resolver a trilha gerada

Abra o índice da trilha na tabela acima. Para uma trilha recém-gerada, procure o índice em `trilhas/<desafio>-<nivel>/README.md`. O índice mostra a ordem das questões, os pré-requisitos e qual regra do desafio final cada uma prepara. Se você gerar a mesma trilha novamente, a skill cria outra pasta numerada para preservar suas respostas.

Pelo índice, abra a primeira questão. Em Python, o `README.md` da questão explica a tarefa, `solucao.py` é o arquivo que você edita e `test_solucao.py` contém os casos usados para conferir o resultado. No terminal, dentro da pasta dessa questão, execute:

```sh
python3 -m unittest -v
```

## Como aprender com um teste que falhou

É esperado que alguns testes falhem na primeira execução, enquanto `solucao.py` ainda contém o esqueleto. Escolha um caso marcado como `FAIL`, leia no enunciado a regra que ele exercita e preveja a resposta para aquela entrada.

Na mochila, por exemplo, um item de peso 4 cabe quando restam exatamente 4 unidades. Se sua função devolver `False` nesse caso, confira como ela trata a igualdade. Edite `solucao.py` e rode o mesmo comando para verificar tanto esse limite quanto os casos que já passavam.

Quando a suíte mostrar `OK`, siga para a próxima questão pelo índice. Cada questão pode ser executada separadamente.

## Onde editar a skill

O Codex encontra `$gerar-trilha` em `.agents/skills/gerar-trilha/`. Para mudar como as questões são geradas, edite as [instruções da skill](.agents/skills/gerar-trilha/SKILL.md). Para ajustar o que cada nível pressupõe ou ensina, edite o [guia dos níveis](.agents/skills/gerar-trilha/references/niveis.md).
