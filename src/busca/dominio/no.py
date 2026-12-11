from __future__ import annotations

from dataclasses import dataclass

from busca.dominio.estado import Estado


@dataclass(frozen=True)
class No:
    """Nó da árvore de busca que vincula um estado ao seu pai, ação e custo acumulado.

    Nota: não use instâncias de No diretamente em set/dict. O __eq__ e o __hash__
    gerados pelo dataclass percorrem a cadeia de pais recursivamente (O(profundidade)
    e sujeitos a estouro de pilha). Para controle de visitados, use estado.chave().
    """

    estado: Estado
    pai: No | None = None
    acao: str | None = None
    g: int = 0

    def __post_init__(self) -> None:
        if not isinstance(self.estado, Estado):
            raise TypeError("O estado deve ser uma instância de Estado.")
        if self.pai is not None and not isinstance(self.pai, No):
            raise TypeError("O pai deve ser uma instância de No ou None.")
        if type(self.g) is not int or self.g < 0:
            raise ValueError("O custo acumulado g deve ser um inteiro não negativo.")

    def caminho(self) -> list[Estado]:
        """Reconstrói a sequência de estados da raiz até este nó."""
        estados: list[Estado] = []
        atual: No | None = self

        while atual is not None:
            estados.append(atual.estado)
            atual = atual.pai

        estados.reverse()
        return estados

    def acoes(self) -> list[str]:
        """Reconstrói a sequência de ações da raiz até este nó."""
        sequencia: list[str] = []
        atual: No | None = self

        while atual is not None:
            if atual.acao is not None:
                sequencia.append(atual.acao)
            atual = atual.pai

        sequencia.reverse()
        return sequencia
