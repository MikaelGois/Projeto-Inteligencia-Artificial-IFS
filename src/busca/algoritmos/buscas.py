"""Implementações de BFS, DFS, custo uniforme e A*."""

from typing import Any

from busca.algoritmos.fronteira import (
    FronteiraFila,
    FronteiraPilha,
    FronteiraPrioridade,
)
from busca.algoritmos.motor import MotorBusca


class BuscaLargura(MotorBusca):
    """Busca em largura: expande primeiro os nós menos profundos."""

    def _criar_fronteira(self) -> FronteiraFila:
        return FronteiraFila()

    def prioridade(self, no: Any) -> float:
        return float(no.g)


class BuscaProfundidade(MotorBusca):
    """Busca em profundidade: expande o nó inserido mais recentemente."""

    def _criar_fronteira(self) -> FronteiraPilha:
        return FronteiraPilha()

    def prioridade(self, no: Any) -> float:
        return float(-no.g)


class BuscaCustoUniforme(MotorBusca):
    """Expande sempre o nó de menor custo acumulado g(n)."""

    def _criar_fronteira(self) -> FronteiraPrioridade:
        return FronteiraPrioridade()

    def prioridade(self, no: Any) -> float:
        return float(no.g)


class BuscaAEstrela(MotorBusca):
    """Expande o nó de menor f(n) = g(n) + h(n)."""

    def __init__(self, heuristica: Any) -> None:
        super().__init__()
        self.heuristica = heuristica

    def _criar_fronteira(self) -> FronteiraPrioridade:
        return FronteiraPrioridade()

    def prioridade(self, no: Any) -> float:
        return float(no.g + self.heuristica.h(no.estado))
