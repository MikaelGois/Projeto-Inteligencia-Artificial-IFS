from __future__ import annotations

from busca.dominio.estado import Estado


class EstadoPuzzle(Estado):
    # 1. Constante do objetivo: 0 = vazio, leitura esquerda -> direita, cima -> baixo
    OBJETIVO: tuple[int, ...] = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    # Deslocamentos possíveis para o espaço vazio: (nome_da_acao, delta_linha, delta_coluna)
    _MOVIMENTOS: tuple[tuple[str, int, int], ...] = (
        ("CIMA", -1, 0),
        ("BAIXO", 1, 0),
        ("ESQUERDA", 0, -1),
        ("DIREITA", 0, 1)
    )

    # 2. Construtor com validação estrita
    def __init__(self, tabuleiro: tuple[int, ...]) -> None:
        if not isinstance(tabuleiro, tuple):
            raise TypeError("O tabuleiro deve ser uma tupla.")
        if len(tabuleiro) != 9 or not all(type(v) is int for v in tabuleiro) or set(tabuleiro) != set(range(9)):
            raise ValueError("O tabuleiro deve ter exatamente 9 inteiros distintos de 0 a 8.")
        self._tabuleiro: tuple[int, ...] = tabuleiro

    # 3. Chave imutável para uso em set/dict (controle de visitados)
    def chave(self) -> tuple[int, ...]:
        return self._tabuleiro

    # 4. Verificação de estado objetivo
    def eh_objetivo(self) -> bool:
        return self._tabuleiro == self.OBJETIVO

    # 5. Geração de sucessores sem mutar o estado original
    def sucessores(self) -> list[tuple[EstadoPuzzle, str]]:
        indice_vazio = self._tabuleiro.index(0)
        linha = indice_vazio // 3
        coluna = indice_vazio % 3

        resultado: list[tuple[EstadoPuzzle, str]] = []

        for acao, delta_linha, delta_coluna in self._MOVIMENTOS:
            nova_linha = linha + delta_linha
            nova_coluna = coluna + delta_coluna

            if 0 <= nova_linha < 3 and 0 <= nova_coluna < 3:
                novo_indice = nova_linha * 3 + nova_coluna
                novo_tabuleiro = list(self._tabuleiro)
                # Troca o espaço vazio com o número adjacente
                novo_tabuleiro[indice_vazio], novo_tabuleiro[novo_indice] = (
                    novo_tabuleiro[novo_indice], 
                    novo_tabuleiro[indice_vazio]
                )
                resultado.append((EstadoPuzzle(tuple(novo_tabuleiro)), acao))

        return resultado

    # 6. Representação legível 3x3 para logs e prints
    def __repr__(self) -> str:
        linhas: list[str] = []
        for inicio in range(0, 9, 3):
            celulas = [
                "_" if valor == 0 else str(valor)
                for valor in self._tabuleiro[inicio:inicio + 3]
            ]
            linhas.append(" ".join(celulas))
        return "\n".join(linhas)

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, EstadoPuzzle):
            return NotImplemented
        return self._tabuleiro == outro._tabuleiro

    def __hash__(self) -> int:
        return hash(self._tabuleiro)