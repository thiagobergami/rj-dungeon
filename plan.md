# Plano de implementação da skill de trilhas do RJ

RJ deve conseguir abrir a primeira questão, escrever algumas linhas e descobrir pelos testes se entendeu a regra. Ao chegar à última, ele já terá praticado cada operação necessária para resolver o desafio que motivou a trilha. O nível informa onde começar. O desafio determina onde terminar.

## 1. Definir como pedir uma trilha

- [x] Criar `.agents/skills/gerar-trilha/SKILL.md` com o nome `gerar-trilha`, uma descrição de quando usar a skill e instruções de geração em português. Documentar no README do repositório um pedido que aponte para esse arquivo.
- [x] Aceitar dois dados obrigatórios, nível e desafio. Exemplo de pedido completo: “Use a skill gerar-trilha. Nível bronze. Quero que RJ implemente uma mochila de RPG que receba uma sequência de pesos e guarde, em ordem, cada item que ainda couber.”
- [x] Usar a linguagem indicada no pedido. Como padrão inicial proposto, usar Python 3 com `unittest` para que RJ possa começar com a biblioteca padrão. Registrar a linguagem e o comando de execução na trilha. Se o desafio já exigir outra linguagem, usar o executor de testes correspondente.

## 2. Escolher o ponto de partida pelo que RJ consegue fazer

- [x] Registrar os nove perfis abaixo em `.agents/skills/gerar-trilha/references/niveis.md`. A coluna de entrada descreve o que a skill pode presumir. A última coluna dá um exemplo de como verificar o domínio de um objetivo ao fim de uma sequência. Os exemplos podem ser substituídos por tarefas equivalentes no tema escolhido.

### Fundamentos de programação

| Nível | O que RJ já consegue fazer na entrada | O que ensinar em seguida | Como reconhecer o domínio |
| --- | --- | --- | --- |
| **iron · iniciante** | Pode começar do zero, inclusive sem saber executar um arquivo. | Executar um programa curto, distinguir número, texto e booleano, guardar um valor em uma variável, comparar valores e escolher um resultado com `if`. Introduzir cada operação em uma questão separada. | Dada a assinatura de uma função, decide se um item cabe. Prevê o resultado quando peso e capacidade são iguais e confirma a previsão executando o teste. |
| **bronze · laços e arrays** | Escreve um `for` para percorrer uma lista, acessa um elemento por índice e usa uma condição dentro do laço. Consegue acompanhar à mão os valores de uma pequena sequência. | Usar contador e acumulador, distinguir o item atual do estado que passa à próxima iteração, construir uma lista de saída e decidir quando continuar ou encerrar a busca. | Seleciona os itens da mochila em ordem, desconta cada peso aceito e continua após uma recusa. Para capacidade 5 e pesos `[4, 3, 1]`, devolve `[4, 1]` e explica por que o último item entrou. |
| **silver · estagiário** | Escreve funções com parâmetros e retorno, combina laços e condições para transformar listas e localiza uma divergência entre o resultado esperado e o obtido. Trabalha com exemplos e uma tarefa bem delimitada. | Decompor uma tarefa em funções, representar pares chave–valor em um dicionário, agrupar ocorrências e escrever um teste para um caso de borda. | Recebe uma lista de itens coletados e produz um inventário com a quantidade por nome. Divide o trabalho em funções e escreve casos para nomes repetidos e inventário vazio. |

### Desenvolvimento de funcionalidades e componentes

| Nível | O que RJ já consegue fazer na entrada | O que ensinar em seguida | Como reconhecer o domínio |
| --- | --- | --- | --- |
| **gold · júnior** | Implementa uma funcionalidade pequena a partir de regras explícitas. Combina funções e coleções, escreve testes unitários e reproduz um defeito a partir de uma entrada. | Definir o contrato de um módulo, validar entradas antes de alterar o estado e acrescentar um teste de regressão ao corrigir uma regra. | Implementa a transferência de itens entre inventários. Se o saldo for insuficiente, o teste verifica o erro e os saldos dos dois inventários após a tentativa. |
| **platinum · pleno** | Conduz uma mudança em um componente com autonomia, separa a regra de negócio da entrada e saída, testa a integração entre módulos e estima o custo de uma busca ou de laços aninhados. | Escolher entre varredura, índice e pré-processamento com base na frequência de consultas e atualizações. Comparar custo de tempo, memória e manutenção usando dados do desafio. | Acelera consultas de estoque por nome mantendo o resultado após inserções e remoções. Um contador de visitas expõe varreduras repetidas. RJ explica quanto o índice custa em memória e em cada escrita. |
| **emerald · sênior** | Transforma um requisito ambíguo em regras verificáveis, identifica o que deve permanecer verdadeiro após cada operação e investiga falhas entre componentes. | Raciocinar sobre ordem das operações, atomicidade e idempotência quando o desafio envolver estado. Definir o comportamento diante de interrupções e construir um teste que reproduza a falha. | Resolve uma transferência interrompida e reenviada. Ao simular uma falha entre débito e crédito, os testes verificam a recuperação, a conservação do total de itens e a ausência de débito duplicado. |

### Escala, liderança técnica e síntese

| Nível | O que RJ já consegue fazer na entrada | O que ensinar em seguida | Como reconhecer o domínio |
| --- | --- | --- | --- |
| **diamond · sênior em big tech** | Diagnostica gargalos com medições, estima custos em função do tamanho da entrada e preserva a correção de um componente sob falhas. | Projetar para um limite explícito de recursos. Praticar processamento incremental, memória limitada ou particionamento conforme o gargalo real do desafio. | Encontra os dez maiores pesos de um fluxo que só pode ser lido uma vez. Os testes comparam a saída com uma ordenação de referência e instrumentam a coleção de candidatos para verificar o limite de dez itens. |
| **master · tech lead** | Define interfaces entre componentes, identifica consumidores afetados por uma mudança e consegue explicar a outra pessoa como implementar e testar uma parte do sistema. | Fatiar uma mudança entre responsáveis, negociar compatibilidade e escolher a ordem de migração e reversão. | Evolui o formato de um inventário usado por dois consumidores. Entrega testes para as combinações de versões previstas em cada etapa e explica como outra pessoa poderia migrar ou reverter um consumidor. Os testes verificam a compatibilidade. A clareza da orientação é avaliada lendo o plano. |
| **challenger · referência aspiracional “Google”** | Compara algoritmos e desenhos de sistema, explicita as hipóteses de correção, quantifica custos e planeja a evolução de contratos. | Combinar essas competências em um problema aberto. Escolher garantias sob restrições simultâneas, derivar uma solução e identificar em que condições ela deixa de funcionar. | Calcula os dez maiores itens globais de inventários particionados. Define identidade e desempate, limita os candidatos enviados por partição e lida com reenvios. Compara a saída com uma referência centralizada, mede o volume transmitido e justifica por que descartar candidatos locais preserva o resultado sob as hipóteses declaradas. |

### Como aplicar a escala

Começar pelo nível informado e usar o primeiro exercício para observar o pré-requisito mais importante do desafio. Se RJ domina laços, mas ainda confunde parâmetro e retorno, a trilha bronze pode fornecer a assinatura pronta e incluir uma questão curta sobre retorno. Se ele já resolve a questão e explica o resultado com uma entrada nova, seguir para o próximo objetivo. Calibrar por conceito evita fazer RJ repetir toda uma faixa por uma lacuna pontual.

Os perfis de carreira são aproximações pedagógicas deste repositório. Nos níveis avançados, observar separadamente profundidade técnica e responsabilidade por decisões que afetam outras pessoas. Uma pessoa pode resolver o problema de memória de diamond e ainda precisar de orientação para a migração de master. Um desafio simples continua simples em qualquer faixa: se RJ já domina todas as suas regras, usar uma integração curta e oferecer extensões de escopo como opcionais.

### Base da proposta

- O CS50 introduz variáveis, condições e laços antes de aprofundar arrays, busca, ordenação e estruturas de dados. O CS2023 distingue explicar, aplicar, avaliar e desenvolver uma solução. Essa distinção orienta os verbos da tabela: percorrer uma coleção, escolher sua representação e justificar seu custo demonstram competências diferentes. [Harvard CS50 — programa da disciplina](https://cs50.harvard.edu/college/2026/fall/syllabus/) · [CS2023 — modelo de conhecimento](https://csed.acm.org/wp-content/uploads/2024/04/1.3-Introduction-to-Knowledge-Model.pdf#page=3)
- O SFIA descreve progressão em desenvolvimento de software por autonomia, complexidade e responsabilidade técnica. A matriz pública da Monzo acrescenta exemplos de escopo, orientação de colegas e coordenação de mudanças. Essas referências orientam a passagem de uma tarefa delimitada para um componente e depois para decisões compartilhadas entre equipes. [SFIA 9 — desenvolvimento de software](https://sfia-online.org/en/sfia-9/skills/programming-software-development) · [Monzo — Engineering Progression Framework, v4.1](https://monzo.com/documents/engineering-progression-framework-v4-1.pdf#page=18)
- A referência ao Google em challenger vem da proposta do RJ Dungeon. A escolha de exercícios combina os três aspectos discutidos no livro de engenharia da empresa: evolução do software ao longo do tempo, escala e decisões entre objetivos concorrentes. O enquadramento nos nove níveis é uma adaptação para o aprendizado do RJ. [Software Engineering at Google — capítulo 1](https://abseil.io/resources/swe-book/html/ch01.html)

## 3. Construir a sequência de trás para frente

- [x] Escrever primeiro o contrato do desafio final. Listar os comportamentos que serão testados e as operações de que RJ precisa para implementá-los. Para a mochila, “ignorar um item pesado e continuar tentando os seguintes” é uma regra diferente de “parar quando encontrar um item pesado”.
- [x] Marcar o que o nível permite presumir. Ordenar o restante por dependência e introduzir uma dificuldade principal por vez. Dar mais apoio na primeira ocorrência de uma técnica e retomá-la depois em um problema com menos pistas.
- [x] Planejar inicialmente **12 a 20 questões, incluindo o desafio final**. Essa faixa é uma proposta ajustável. Acrescentar uma etapa quando houver um salto entre duas questões e juntar etapas quando a única diferença for trocar nomes ou números.
- [x] Montar no índice da trilha uma tabela com questão, pré-requisitos, objetivo e regra final que ela prepara. Conferir se toda regra final aparece antes em uma questão menor. A última questão deve pedir que RJ combine essas operações com dados inéditos.

**Exemplo de progressão para a mochila.** Um trecho da trilha bronze pode começar por decidir se um peso cabe no espaço livre. A questão seguinte pede listar todos os pesos que caberiam individualmente em uma mochila vazia. Depois, RJ passa a atualizar o espaço a cada escolha. Na integração, com capacidade 5 e pesos `[4, 3, 1]`, o resultado deve ser `[4, 1]`. Esse caso mostra por que o programa precisa continuar após recusar o peso 3.

## 4. Gerar questões que RJ consiga resolver e testar

- [x] Criar uma pasta por trilha em `trilhas/<desafio>-<nivel>/`, com índice em `README.md` e questões numeradas. Em Python, cada pasta de questão contém `README.md`, `solucao.py` com a assinatura inicial e `test_solucao.py`. Cada questão roda isoladamente, inclusive se uma anterior ainda estiver incompleta. Preservar as respostas do RJ ao gerar outra edição de uma trilha já iniciada.
- [x] Em cada enunciado, incluir tarefa, pré-requisitos, objetivos observáveis, assinatura ou formato de entrada e saída, domínio válido, exemplo explicado e comando de teste. Para cada objetivo, associar uma leitura específica da W3Schools, GeeksforGeeks ou fonte equivalente. Abrir a página durante a geração e conferir se ela ensina o conceito na linguagem da questão.
- [x] Gerar testes executáveis para cada questão de código, incluindo o desafio final. Cobrir o exemplo público, uma entrada inédita e limites que distingam soluções plausíveis. Restringir os testes ao contrato publicado. No diretório de uma questão Python, RJ executa `python3 -m unittest -v` e vê qual comportamento falhou.

**Recorte de uma questão bronze.** Implemente `pesos_que_cabem(pesos, capacidade)`. Os pesos e a capacidade são inteiros não negativos. Cada peso é comparado à capacidade total, independentemente dos demais. A saída mantém a ordem e as repetições da entrada.

| Objetivo | Leitura para RJ |
| --- | --- |
| Percorrer uma lista na ordem recebida | [W3Schools — laços em Python](https://www.w3schools.com/python/python_for_loops.asp) |
| Incluir um peso quando ele for menor ou igual à capacidade | [W3Schools — condições em Python](https://www.w3schools.com/python/python_conditions.asp) |

| Entrada | Saída esperada | Comportamento avaliado |
| --- | --- | --- |
| `[4, 1, 6], 5` | `[4, 1]` | Filtra o item pesado e preserva a ordem. |
| `[5, 5], 5` | `[5, 5]` | Aceita igualdade e avalia cada ocorrência separadamente. |
| `[], 5` | `[]` | Aceita uma mochila sem itens candidatos. |
| `[1, 0], 0` | `[0]` | Aplica a mesma regra no limite inferior. |

## 5. Validar a skill antes de usá-la com RJ

- [x] Gerar o mesmo desafio em iron e bronze em diretórios temporários. Comparar a primeira questão, o tamanho dos passos e o contrato final. Em iron, conferir que RJ consegue executar o primeiro teste seguindo apenas o enunciado. Em bronze, conferir que as questões aproveitam o conhecimento prévio de laços e listas.
- [x] Gerar uma trilha avançada com uma restrição mensurável, como processar eventos repetidos sem contabilizá-los duas vezes. Conferir que a dificuldade aparece nos dados e nos testes, e que cada técnica exigida pela integração foi exercitada antes.
- [x] Em cada questão gerada, executar a suíte com o esqueleto, com uma solução de referência temporária e com uma alteração que viole uma regra. O esqueleto deve carregar e falhar por comportamento pendente, a referência deve passar e a alteração deve ser detectada. Na questão acima, substituir a comparação inclusiva por uma estrita deve reprovar o caso `[5, 5], 5`.
- [x] Conferir o índice, abrir as leituras de cada objetivo e executar os comandos exatamente como aparecem para RJ. Considerar a skill pronta quando os pilotos produzirem questões resolvíveis em ordem, com testes reproduzíveis e cobertura de todas as regras do desafio final.

## Resultado dos pilotos em Python

A mochila gerou 12 questões em iron e 12 em bronze. Em iron, RJ começa executando um teste e devolvendo um valor. Em bronze, começa comparando o peso ao espaço disponível. O piloto emerald gerou quatro questões sobre reenvio e rejeição integral de um lote. Nas 28 questões, as referências passaram nos 96 casos de teste e cada suíte detectou um defeito introduzido na sua questão. Os pilotos foram gerados em diretórios temporários.
