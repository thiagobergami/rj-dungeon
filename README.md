# RJ Dungeon

Trilhas de programação para RJ praticar um desafio em etapas. Cada questão traz uma tarefa, material de estudo e testes que ele pode rodar enquanto programa.

## Gerar uma trilha com o Codex

Abra este repositório e faça um pedido como este:

> $gerar-trilha — Nível bronze. Quero implementar uma mochila de RPG que recebe pesos em ordem, guarda cada item que ainda cabe e continua depois de recusar um item.

Informe o nível e o desafio. Você também pode indicar a linguagem. O padrão é Python 3. Para escolher entre iron e challenger, consulte a [descrição dos nove níveis](agents/skills/gerar-trilha/references/niveis.md). Também é possível indicar diretamente o [arquivo da skill](agents/skills/gerar-trilha/SKILL.md) no pedido.

A skill gera um índice em `trilhas/<desafio>-<nivel>/README.md`. Abra a primeira questão pelo índice, edite o arquivo indicado e rode o comando na pasta da questão. Para as trilhas em Python:

```sh
python3 -m unittest -v
```

## Como aprender com um teste que falhou

É esperado que alguns testes falhem na primeira execução, enquanto `solucao.py` ainda contém o esqueleto. Escolha um caso marcado como `FAIL`, leia no enunciado a regra que ele exercita e preveja a resposta para aquela entrada.

Na mochila, por exemplo, um item de peso 4 cabe quando restam exatamente 4 unidades. Se sua função devolver `False` nesse caso, confira como ela trata a igualdade. Edite `solucao.py` e rode o mesmo comando para verificar tanto esse limite quanto os casos que já passavam.

Quando a suíte mostrar `OK`, siga para a próxima questão pelo índice. Cada questão pode ser executada separadamente.
