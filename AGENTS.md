# AGENTS.md — Projeto de Inteligência Artificial (Busca)

## Contexto

Projeto da disciplina de Inteligência Artificial: implementação de algoritmos de busca
cega e heurística (BFS, DFS, custo uniforme e A*) para o quebra-cabeça de 8 peças.
Trabalho em dupla, repositório público no GitHub, avaliação incremental por sprints
(entregas 26/11, 03/12, 10/12 e 17/12).

## Regra principal: uso de IA

O professor proíbe que IA gere o núcleo do algoritmo de IA. Esta é a regra que se
sobrepõe a qualquer pedido de velocidade ou prazo.

- **PROIBIDO**: gerar, completar ou corrigir código de `Estado`, `EstadoPuzzle`,
  `ProblemaBusca`, `No`, `Fronteira` (fila/pilha/prioridade), `MotorBusca`, das buscas
  (largura, profundidade, custo uniforme, A*), das heurísticas e de qualquer cálculo de
  `g(n)`, `h(n)` ou `f(n)`.
- **PERMITIDO**: explicar conceitos, discutir pseudocódigo, revisar código já escrito
  pelos alunos, sugerir nomes e estrutura de pastas, redigir documentação (README,
  definição, relatório), desenhar diagramas e descrever casos de teste.
- Todo código do núcleo deve ser escrito e compreendido pelos alunos, capazes de
  explicá-lo linha a linha na apresentação final.

## Regras de código

- Linguagem: Python 3.11+, apenas biblioteca padrão no núcleo (sem numpy, networkx,
  scipy). `heapq` e `collections` são permitidos por serem estruturas de dados básicas.
- POO obrigatória: usar classes abstratas (`abc.ABC`) e herança para `Estado`,
  `Fronteira`, `Heuristica` e `MotorBusca`; usar polimorfismo em vez de cadeias de
  `if algoritmo == ...`.
- Estados imutáveis (`tuple`). Nenhum método deve alterar o estado que o recebeu.
- PEP 8, type hints em métodos públicos e docstrings curtas em português.
- Nomes de classes e métodos em português, coerentes com o domínio (`No`, `Heuristica`,
  `sucessores`, `eh_objetivo`).
- Não adicionar dependências sem justificar no README.

## Convenções do domínio

- `EstadoPuzzle` é imutável: o tabuleiro é uma `tuple` e nunca muda depois de criado.
- Igualdade e hash são definidos pelo tabuleiro (`__eq__`/`__hash__`). Dois estados com
  o mesmo tabuleiro são iguais e podem ir direto em `set`/`dict`.
- `chave()` devolve a `tuple` do tabuleiro e é o que a busca usa em `visitados` e em
  `dict` de custos. Nunca guarde objeto `No` em `visitados`, só a chave.
- Ação é uma string em maiúsculas (`"CIMA"`, `"BAIXO"`, `"ESQUERDA"`, `"DIREITA"`),
  usada no caminho e nos prints.
- Quem mudar uma dessas convenções atualiza esta seção no mesmo commit.

## Testes

- Framework: `pytest`. Todo método público novo precisa de teste.
- Nomear no padrão `test_<classe>_<comportamento>`.
- Cobrir, no mínimo: geração de sucessores, teste de objetivo, imutabilidade,
  solubilidade, admissibilidade das heurísticas, custo do caminho e a equivalência
  `A*(h=0)` com custo uniforme.
- Nenhum commit deve deixar a suíte quebrada.

## Divisão do trabalho

- **Mikael**: `src/busca/dominio/` (estado, problema, nó, solubilidade) e
  `src/busca/heuristicas/`.
- **Ricardo**: `src/busca/algoritmos/` (fronteiras, motor e as quatro buscas) e
  `src/busca/app/benchmark.py`.
- Revisão cruzada obrigatória antes do merge: Mikael revisa os algoritmos, Ricardo
  revisa o domínio. Os dois precisam saber explicar todo o código na apresentação.
- Fora de escopo nesta entrega: conflito linear, busca bidirecional, IDA*, interface
  gráfica.

## Fluxo de branches e revisão

- `main` é o entregável e deve estar sempre verde.
- Trabalho novo sai de `main` em branch `feat/<assunto>`, `test/<assunto>` ou
  `docs/<assunto>`.
- Push da branch e PR para `main`, revisada pelo outro integrante antes do merge.
- A revisão precisa ter ao menos uma pergunta ou sugestão concreta; "LGTM" não conta.
- Merge com squash, título no imperativo e branch apagada depois.
- Nenhuma PR aberta no dia da entrega: merge antes de criar a tag.

## Processo

- Commits pequenos, mensagens no imperativo e específicas
  (ex.: `Adiciona heurística de Manhattan`; evitar `update`).
- Uma tag por entrega: `entrega-1`, `entrega-2`, `entrega-3`, `entrega-4`.
- Antes de mudanças estruturais, propor o plano e esperar confirmação.
- Nunca apagar arquivos do usuário sem pedir.
- Manter o README atualizado ao fim de cada sprint.

## Débitos técnicos (corrigir até a entrega final)

Adiados de propósito para não travar o protótipo:

- `puzzle.py:22`: linha do `__init__` com 112 colunas.
- `puzzle.py:51` e `tests/test_puzzle.py:27`: espaço no fim da linha.
- `puzzle.py`: comentários numerados (`# 1.` … `# 6.`) devem virar docstrings.
- `puzzle.py`: vírgula final ausente no último item de `_MOVIMENTOS`.
- `tests/test_puzzle.py`: uma linha em branco antes do último teste; PEP 8 pede duas.
- `puzzle.py`: `__repr__` multi-linha atrapalha dentro de listas; separar em
  `__repr__` compacto + `desenhar()`.

## Definição de pronto (por sprint)

- O código roda sem erro, os testes passam, o README explica o que foi entregue e o
  histórico de commits mostra a evolução do trabalho.
