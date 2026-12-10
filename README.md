# Busca em Espaço de Estados — Quebra-cabeça de 8 Peças

Projeto final da disciplina de Inteligência Artificial (IFS — Campus Itabaiana).

Implementação, sem bibliotecas de IA, de algoritmos de **busca cega** (largura,
profundidade e custo uniforme) e **busca heurística** (A*) aplicados ao
quebra-cabeça de 8 peças, com comparação de desempenho entre estratégias e
heurísticas.

## Descrição do problema

O quebra-cabeça de 8 peças é um tabuleiro 3×3 com oito peças numeradas e um espaço
vazio. O objetivo é partir de uma configuração qualquer e chegar à configuração final

```
1 2 3
4 5 6
7 8 _
```

movendo apenas peças adjacentes ao espaço vazio. O custo de cada movimento é 1, o que
torna o problema um bom laboratório para comparar busca não informada e busca
informada.

## Tema escolhido

**Algoritmos de Busca (Busca Cega e Heurística)** — item 1 do roteiro do professor.

## Estratégias comparadas

| Algoritmo      | Tipo        | Prioridade de expansão        | Ótimo? |
| -------------- | ----------- | ----------------------------- | ------ |
| Largura (BFS)  | Cega        | menor profundidade            | sim    |
| Profundidade   | Cega        | maior profundidade            | não    |
| Custo uniforme | Cega        | menor `g(n)`                  | sim    |
| A*             | Heurística  | menor `f(n) = g(n) + h(n)`    | sim, com `h` admissível |

Heurísticas: peças fora do lugar e distância de Manhattan.

## Estrutura do projeto

```
src/busca/dominio/      # Estado, movimentos, problema
src/busca/algoritmos/   # fronteiras, motor e algoritmos
src/busca/heuristicas/  # funções h(n)
src/busca/app/          # CLI e benchmark
docs/                   # definição e diagrama de classes
tests/                  # testes unitários (pytest)
```

## Instalação

Requisitos: Python 3.11 ou superior.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

## Execução

```bash
python -m busca.app.cli
```

## Testes

```bash
pytest
```

## Resultados

> Seção preenchida na entrega final: tabela comparando algoritmos e heurísticas
> (custo da solução, nós expandidos, tempo) e exemplos de execuções bem-sucedidas e
> mal-sucedidas.

## Equipe

- Mikael
- Ricardo

## Referências

RUSSELL, Stuart; NORVIG, Peter. *Inteligência Artificial: Uma Abordagem Moderna*.
4. ed. Rio de Janeiro: Elsevier.
