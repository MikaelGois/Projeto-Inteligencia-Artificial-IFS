"""Demonstração mínima da estrutura do projeto.

Este arquivo é apenas o "Hello World" da estrutura pedido na Entrega 1: ele não
contém lógica de busca nem de domínio. As classes do projeto devem ser
implementadas pelos alunos (ver AGENTS.md).
"""

TABULEIRO_INICIAL = (1, 2, 3, 4, 0, 5, 6, 7, 8)


def imprimir_tabuleiro(tabuleiro: tuple[int, ...]) -> None:
    """Imprime o tabuleiro em formato 3x3, usando espaço para o vazio."""
    for linha in range(3):
        celulas = tabuleiro[linha * 3 : linha * 3 + 3]
        print(" ".join("_" if celula == 0 else str(celula) for celula in celulas))


def main() -> None:
    print("Projeto de busca no quebra-cabeça de 8 peças")
    print("Tabuleiro inicial:")
    imprimir_tabuleiro(TABULEIRO_INICIAL)


if __name__ == "__main__":
    main()
