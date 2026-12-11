"""Execução comparativa dos algoritmos em problemas fornecidos."""

from dataclasses import asdict
from typing import Any, Callable, Iterable

from busca.algoritmos import (
    BuscaAEstrela,
    BuscaCustoUniforme,
    BuscaLargura,
    BuscaProfundidade,
)


def executar_benchmark(
    problemas: Iterable[tuple[str, Any]],
    heuristicas: Iterable[tuple[str, Any]],
) -> list[dict[str, Any]]:
    """Executa os algoritmos e retorna métricas em registros tabulares.

    Cada problema é um par (nome, ProblemaBusca). Cada heurística é um par
    (nome, objeto que implementa h(estado)).
    """
    resultados: list[dict[str, Any]] = []
    for nome_problema, problema in problemas:
        algoritmos: list[tuple[str, Callable[[], Any]]] = [
            ("BFS", BuscaLargura),
            ("DFS", BuscaProfundidade),
            ("Custo uniforme", BuscaCustoUniforme),
        ]
        for nome_algoritmo, fabrica in algoritmos:
            resultado = fabrica().buscar(problema)
            resultados.append({
                "problema": nome_problema,
                "algoritmo": nome_algoritmo,
                **asdict(resultado),
                "caminho": len(resultado.caminho),
            })
        for nome_heuristica, heuristica in heuristicas:
            resultado = BuscaAEstrela(heuristica).buscar(problema)
            resultados.append({
                "problema": nome_problema,
                "algoritmo": f"A* ({nome_heuristica})",
                **asdict(resultado),
                "caminho": len(resultado.caminho),
            })
    return resultados


def imprimir_tabela(resultados: list[dict[str, Any]]) -> None:
    """Imprime uma tabela simples sem dependências externas."""
    colunas = (
        "problema", "algoritmo", "custo", "nos_expandidos",
        "nos_gerados", "fronteira_maxima", "tempo",
    )
    larguras = {
        coluna: max(len(coluna), *(len(str(linha[coluna])) for linha in resultados))
        for coluna in colunas
    } if resultados else {coluna: len(coluna) for coluna in colunas}

    print(" | ".join(coluna.ljust(larguras[coluna]) for coluna in colunas))
    print("-+-".join("-" * larguras[coluna] for coluna in colunas))
    for linha in resultados:
        valores = []
        for coluna in colunas:
            valor = linha[coluna]
            if coluna == "tempo":
                valor = f"{valor:.6f}s"
            valores.append(str(valor).ljust(larguras[coluna]))
        print(" | ".join(valores))
