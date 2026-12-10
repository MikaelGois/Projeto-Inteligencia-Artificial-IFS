# Definição do Projeto — Busca no Quebra-cabeça de 8 Peças

Documento de definição exigido na Entrega 1.

## 1. Problema

Dado um tabuleiro 3×3 com as peças de 1 a 8 e um espaço vazio, encontrar a sequência
de movimentos que leva da configuração inicial à configuração final

```
1 2 3
4 5 6
7 8 _
```

movendo apenas peças adjacentes ao espaço vazio, com custo 1 por movimento.

## 2. Tema

Algoritmos de Busca (Busca Cega e Heurística).

## 3. Por que este problema

- O espaço de estados tem 9!/2 = 181.440 estados alcançáveis: grande o suficiente para
  diferenciar as estratégias, pequeno o suficiente para rodar em segundos.
- Permite comparar busca cega e heurística no **mesmo** domínio, o que torna a análise
  de resultados honesta.
- As heurísticas clássicas (peças fora do lugar e distância de Manhattan) são fáceis de
  provar admissíveis, o que rende discussão teórica na apresentação.
- O núcleo do algoritmo é viável de implementar à mão em Python puro, sem bibliotecas.

## 4. Escopo

**Será feito**

- Representação imutável do estado e geração de sucessores.
- Detecção de estados insolúveis (paridade de inversões).
- Busca em largura, em profundidade, de custo uniforme e A*.
- Heurísticas: peças fora do lugar e distância de Manhattan.
- Métricas por execução: custo do caminho, nós expandidos, nós gerados, tamanho máximo
  da fronteira e tempo.
- CLI de demonstração e script de benchmark com tabela de resultados.
- Testes unitários com `pytest`.

**Não será feito**

- Interface gráfica (apenas CLI e logs).
- Aprendizado de máquina ou qualquer técnica além de busca.
- Uso de bibliotecas prontas de busca ou de grafos.
- Algoritmos fora do escopo desta entrega: conflito linear, busca bidirecional e IDA*.

## 5. Organização do código (UML)

Ver `docs/diagrama-classes.puml`. Abstrações principais:

- `Estado`: interface do domínio (`sucessores`, `eh_objetivo`, `chave`).
- `EstadoPuzzle8`: implementação concreta do tabuleiro.
- `ProblemaBusca`: estado inicial, objetivo e custo de passo.
- `No`: estado, pai, ação e custo acumulado `g`.
- `Fronteira`: interface da estrutura de exploração, com implementações fila, pilha e
  fila de prioridade.
- `MotorBusca`: template method `buscar(problema)`; subclasses definem a política de
  expansão.
- `Heuristica`: interface `h(estado)`, com implementações concreta.
- `ResultadoBusca`: caminho, métricas e tempo.

## 6. Critérios de sucesso

- A* encontra solução ótima com as duas heurísticas admissíveis.
- A* expande menos nós que a busca de custo uniforme nas mesmas instâncias.
- DFS pode encontrar solução não ótima — comportamento documentado.
- Estados insolúveis são detectados antes da busca.

## 7. Riscos e limitações

- BFS e custo uniforme podem consumir muita memória em instâncias difíceis.
- A* com heurística fraca se aproxima do custo uniforme.
- Tempo de execução cresce rápido com a distância da solução.

## 8. Divisão de responsabilidades

- **Mikael**: `src/busca/dominio/` (estado, problema, nó, solubilidade) e
  `src/busca/heuristicas/`.
- **Ricardo**: `src/busca/algoritmos/` (fronteiras, motor e as quatro buscas) e
  `src/busca/app/benchmark.py`.
- Revisão cruzada obrigatória antes de cada merge: quem escreveu o domínio revisa os
  algoritmos e vice-versa. Se um dos dois não consegue explicar um arquivo, ele não
  está pronto.
