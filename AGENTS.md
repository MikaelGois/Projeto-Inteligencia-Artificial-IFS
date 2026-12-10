# AGENTS.md — Projeto de Inteligência Artificial (Busca)

## Contexto

Projeto da disciplina de Inteligência Artificial: implementação de algoritmos de busca
cega e heurística (BFS, DFS, custo uniforme e A*) para o quebra-cabeça de 8 peças.
Trabalho em dupla, repositório público no GitHub, avaliação incremental por sprints
(entregas 26/11, 03/12, 10/12 e 17/12).

## Regra principal: uso de IA

O professor proíbe que IA gere o núcleo do algoritmo de IA. Esta é a regra que se
sobrepõe a qualquer pedido de velocidade ou prazo.

- **PROIBIDO**: gerar, completar ou corrigir código de `Estado`, `EstadoPuzzle8`,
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

## Testes

- Framework: `pytest`. Todo método público novo precisa de teste.
- Nomear no padrão `test_<classe>_<comportamento>`.
- Cobrir, no mínimo: geração de sucessores, teste de objetivo, imutabilidade,
  solubilidade, admissibilidade das heurísticas, custo do caminho e a equivalência
  `A*(h=0)` com custo uniforme.
- Nenhum commit deve deixar a suíte quebrada.

## Processo

- Commits pequenos, mensagens no imperativo e específicas
  (ex.: `Adiciona heurística de Manhattan`; evitar `update`).
- Uma tag por entrega: `entrega-1`, `entrega-2`, `entrega-3`, `entrega-4`.
- Antes de mudanças estruturais, propor o plano e esperar confirmação.
- Nunca apagar arquivos do usuário sem pedir.
- Manter o README atualizado ao fim de cada sprint.

## Definição de pronto (por sprint)

- O código roda sem erro, os testes passam, o README explica o que foi entregue e o
  histórico de commits mostra a evolução do trabalho.
