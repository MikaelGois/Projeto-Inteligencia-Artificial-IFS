from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Hashable, Sequence


class Estado(ABC):
    """Classe base abstrata para estados de problemas de busca.

    Contrato para implementações concretas:
    - Estados devem ser imutáveis após a criação.
    - ``chave()`` deve retornar um valor ``Hashable`` consistente com
      ``__eq__`` e ``__hash__`` (dois estados iguais devem produzir a
      mesma chave e o mesmo hash).
    """

    @abstractmethod
    def sucessores(self) -> Sequence[tuple[Estado, str]]:
        """Retorna a sequência de pares (novo_estado, acao) alcançáveis."""

    @abstractmethod
    def eh_objetivo(self) -> bool:
        """Retorna True se o estado atual for o estado objetivo."""

    @abstractmethod
    def chave(self) -> Hashable:
        """Retorna uma chave imutável e hashable para controle de visitados."""
