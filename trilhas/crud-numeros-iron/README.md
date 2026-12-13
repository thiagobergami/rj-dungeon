# CRUD de números · nível ferro (iron)

O desafio é manter uma lista de inteiros em memória. Você vai adicionar, consultar, atualizar e excluir números. Essas quatro operações formam um CRUD, sigla em inglês para *Create, Read, Update, Delete*.

São **18 questões** porque, no nível ferro, ler um valor, escolher uma posição e decidir se ela existe são aprendizados distintos. Você pratica cada um separadamente antes de combinar as quatro operações na última questão.

## Como começar

Você precisa de Python 3 e de um editor de texto. Os testes usam `unittest`, que acompanha o Python. Abra a [questão 01](01/README.md). No terminal, a partir da raiz do repositório, rode estes comandos, um de cada vez.

```sh
cd trilhas/crud-numeros-iron/01
python3 -m unittest -v
```

Na primeira execução, procure o teste marcado com `FAIL`. Leia o enunciado, edite `solucao.py`, salve e execute novamente o segundo comando. Quando aparecer `OK`, abra a questão seguinte pelo quadro abaixo. Cada pasta tem seu próprio arquivo de solução e seus próprios testes.

## O que o CRUD deve fazer

A lista pode estar vazia e aceita inteiros positivos, negativos, zero e valores repetidos. As operações recebem a mesma lista e, quando precisam de uma posição, recebem um índice inteiro. A primeira posição é `0`. Uma lista de tamanho três tem os índices válidos `0`, `1` e `2`.

| Chamada | Efeito na lista e valor devolvido |
| --- | --- |
| `adicionar(numeros, valor)` | Acrescenta `valor` ao fim da lista recebida e devolve `None`. |
| `consultar(numeros, indice)` | Devolve o número nessa posição, ou `None` se a posição não existir. A lista conserva seus valores e sua ordem. |
| `atualizar(numeros, indice, valor)` | Troca o número nessa posição e devolve `None`. Com índice inválido, devolve `None` e preserva a lista. |
| `excluir(numeros, indice)` | Remove o número nessa posição e devolve `None`. Os números seguintes avançam uma posição. Com índice inválido, devolve `None` e preserva a lista. |

Por exemplo, partindo de `[8, 3]`, adicionar `8` produz `[8, 3, 8]`. Atualizar a posição `2` para `5` produz `[8, 3, 5]`. Excluir a posição `1` deixa `[8, 5]`. Agora consultar a posição `1` devolve `5`, e consultar a posição `2` devolve `None`.

## Percurso

| Questão | Pré-requisitos | O que você vai fazer | Regra do CRUD que vai praticar |
| --- | --- | --- | --- |
| [01 · O primeiro teste](01/README.md) | Nenhum | Editar um número e rodar o teste | Um resultado pode ser conferido com um valor esperado. |
| [02 · Guardar e devolver](02/README.md) | 01 | Guardar o número recebido e devolvê-lo | O resultado pode depender do valor recebido. |
| [03 · Começar com uma lista vazia](03/README.md) | 02 | Criar uma lista sem elementos | O cadastro pode começar vazio. |
| [04 · Formar uma lista](04/README.md) | 03 | Reunir três inteiros na ordem recebida | A lista conserva a ordem e aceita repetidos. |
| [05 · A primeira posição](05/README.md) | 04 | Ler o primeiro número | O primeiro índice é zero. |
| [06 · Escolher uma posição](06/README.md) | 05 | Ler um número pelo índice recebido | O índice identifica qual ocorrência consultar. |
| [07 · Medir a lista](07/README.md) | 06 | Obter o tamanho e relacioná-lo à última posição | O tamanho fica logo depois do último índice válido. |
| [08 · Reconhecer índice negativo](08/README.md) | 06 | Decidir se um índice é menor que zero | A faixa de índices começa em zero. |
| [09 · Reconhecer o limite superior](09/README.md) | 06, 07 | Comparar o índice com o tamanho | Um índice igual ou superior ao tamanho está fora da lista. |
| [10 · Decidir se a posição existe](10/README.md) | 08, 09 | Combinar os dois limites | Só posições dentro da faixa são válidas. |
| [11 · Consultar com segurança](11/README.md) | 06, 10 | Escolher entre devolver o número e devolver `None` | Uma consulta sinaliza uma posição inexistente. |
| [12 · Adicionar ao fim](12/README.md) | 03, 04 | Fazer inclusões sucessivas | Cada novo número entra no fim da mesma lista. |
| [13 · Atualizar uma posição](13/README.md) | 06, 09 | Substituir um número pelo índice | Só o elemento escolhido recebe o novo valor. |
| [14 · Proteger a atualização](14/README.md) | 10, 13 | Conferir a posição antes da troca | Uma atualização inválida preserva os dados. |
| [15 · Excluir uma posição](15/README.md) | 06, 09 | Remover um elemento pelo índice | Os elementos seguintes avançam e mantêm a ordem. |
| [16 · Proteger a exclusão](16/README.md) | 10, 15 | Conferir a posição antes de excluir | Uma exclusão inválida preserva os dados, inclusive na lista vazia. |
| [17 · Consultar depois de excluir](17/README.md) | 11, 16 | Prever e conferir a leitura depois da remoção | A consulta usa as posições que existem naquele momento. |
| [18 · CRUD completo](18/README.md) | 12, 14, 17 | Combinar as quatro operações | Cada operação trabalha com a lista deixada pela anterior. |
