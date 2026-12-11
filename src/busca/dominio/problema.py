from __future__ import annotations

from dataclasses import dataclass

from busca.dominio.estado import Estado


@dataclass(frozen=True)
class ProblemaBusca:
    """Define uma instância de problema de busca (estado inicial, objetivo e custo)."""

    inicial: Estado
    objetivo: Estado
    custo_passo: int = 1

    def __post_init__(self) -> None:
        if not isinstance(self.inicial, Estado):
            raise TypeError("O estado inicial deve ser uma instância de Estado.")
        if not isinstance(self.objetivo, Estado):
            raise TypeError("O estado objetivo deve ser uma instância de Estado.")
        if not self.objetivo.eh_objetivo():
            raise ValueError(
                "O estado passado em objetivo deve satisfazer eh_objetivo()."
            )
        if type(self.custo_passo) is not int or self.custo_passo <= 0:
            raise ValueError("O custo_passo deve ser um inteiro positivo.")
