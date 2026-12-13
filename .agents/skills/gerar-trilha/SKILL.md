---
name: gerar-trilha
description: Gera uma trilha de exercícios de programação em português para o RJ Dungeon quando o usuário indica um nível e um desafio. Inclui arquivos de solução inicial, testes automatizados locais e leituras por objetivo.
---

# Gerar uma trilha para RJ

Crie a trilha no repositório. RJ deve conseguir abrir a primeira questão, editar a solução e executar os testes. Ao chegar à última questão, ele já deve ter praticado cada regra necessária.

## Escolha o ponto de partida

1. Identifique o desafio e um dos níveis definidos em [Níveis do RJ Dungeon](references/niveis.md). Se faltar uma dessas entradas ou o nível for desconhecido, peça a informação específica. Use a linguagem pedida ou exigida pelo desafio. O padrão é Python 3 com `unittest`.
2. Escreva o contrato final antes das questões. Fixe o domínio de entradas, a saída, os limites e as regras que podem mudar o resultado. Consulte na referência o que RJ já faz sozinho. Comece com uma questão curta que exercite o pré-requisito mais relevante. Para iron, entregue o arquivo pronto para editar e mostre como rodar o primeiro teste.
3. Planeje de trás para frente. Para cada regra final, identifique uma questão anterior em que RJ a pratique isoladamente. Depois ordene por dependência, introduza uma dificuldade principal por questão e reduza as pistas ao retomar uma técnica. Mire em 12 a 20 questões incluindo a integração. Ajuste a extensão ao desafio e ao nível, explicando o ajuste no índice. Para domínio já demonstrado, uma integração curta basta.
4. Preserve o escopo combinado. Por exemplo, se a mochila recebe pesos em ordem, ensine a continuar depois de um peso recusado antes de pedir a seleção completa. Ordenar os itens mudaria o problema. Em desafios avançados, transforme limites de recursos e recuperação de falhas em comportamentos observáveis. Reserve a leitura de uma justificativa para competências como comunicar uma decisão.

## Escreva os arquivos para o aluno

Crie `trilhas/<desafio>-<nivel>/` na raiz do repositório com um nome curto derivado do tema. Se a pasta já existir, preserve a edição anterior e crie a próxima pasta livre, como `mochila-bronze-2`. Uma atualização explicitamente pedida deve preservar o trabalho do aluno. Mantenha cada questão executável por conta própria.

- **Índice** — no `README.md` da trilha, informe nível, desafio final, linguagem, requisitos de execução e como começar. Inclua uma tabela com link para cada questão numerada, pré-requisitos, objetivo e regra final que ela prepara.
- **Enunciado** — no `README.md` de cada questão, escreva em português a tarefa, pré-requisitos, assinatura ou formato de entrada e saída, domínio aceito, exemplo explicado, arquivo a editar e comando de testes com diretório de execução. Para cada objetivo observável, dê pelo menos um link direto para a lição que o ensina. Prefira W3Schools, GeeksforGeeks ou documentação equivalente. Abra cada página distinta e confira assunto e linguagem. Se o acesso falhar, procure outra fonte verificável e declare qualquer pendência.
- **Código inicial** — em Python, use `solucao.py` com a assinatura combinada e um corpo a completar. O módulo deve importar e a suíte deve rodar antes de RJ escrever a solução. Deixe o gabarito fora da trilha entregue.
- **Testes** — em Python, use `test_solucao.py` na mesma pasta. O comando local é `python3 -m unittest -v`. Em outra linguagem, forneça o equivalente executável e suas dependências. Cubra o exemplo público, dados inéditos e os limites que distinguem soluções plausíveis. Nomeie cada caso pela regra verificada. Use dados e resultados determinísticos. Respeite o contrato e aceite implementações diferentes com o mesmo comportamento.

## Valide a edição

Para cada questão, inclusive a final, rode o comando documentado com o esqueleto. Confirme que ao menos um teste falha por funcionalidade pendente. Em uma cópia temporária da questão, execute a mesma suíte com uma solução de referência e depois com uma alteração plausível que quebre a regra. A referência deve passar em todos os casos e a alteração deve falhar pelo motivo previsto. Por exemplo, trocar `<=` por `<` deve reprovar o caso do item com peso igual ao espaço livre.

Confira os links do índice, a leitura de cada objetivo e a correspondência entre regras finais e questões preparatórias. Ao entregar, aponte para o índice e o primeiro exercício, mostre o primeiro comando e relate quais verificações executou. Se alguma verificação ficou pendente, identifique a questão e o motivo.
