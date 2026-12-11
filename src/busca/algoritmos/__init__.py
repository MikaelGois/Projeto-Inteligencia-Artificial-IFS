"""Estruturas e algoritmos de busca."""

from busca.algoritmos.buscas import (
    BuscaAEstrela,
    BuscaCustoUniforme,
    BuscaLargura,
    BuscaProfundidade,
)
from busca.algoritmos.fronteira import (
    Fronteira,
    FronteiraFila,
    FronteiraPilha,
    FronteiraPrioridade,
)
from busca.algoritmos.motor import MotorBusca, ResultadoBusca

__all__ = [
    "Fronteira", "FronteiraFila", "FronteiraPilha", "FronteiraPrioridade",
    "MotorBusca", "ResultadoBusca", "BuscaLargura", "BuscaProfundidade",
    "BuscaCustoUniforme", "BuscaAEstrela",
]
