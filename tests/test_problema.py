import pytest

from busca.dominio.problema import ProblemaBusca
from busca.dominio.puzzle import EstadoPuzzle


def test_problemabusca_criacao_com_custo_padrao() -> None:
    inicial = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    objetivo = EstadoPuzzle(EstadoPuzzle.OBJETIVO)

    problema = ProblemaBusca(inicial=inicial, objetivo=objetivo)

    assert problema.inicial == inicial
    assert problema.objetivo == objetivo
    assert problema.custo_passo == 1


def test_problemabusca_aceita_custo_passo_customizado() -> None:
    inicial = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    objetivo = EstadoPuzzle(EstadoPuzzle.OBJETIVO)

    problema = ProblemaBusca(inicial=inicial, objetivo=objetivo, custo_passo=3)

    assert problema.custo_passo == 3


def test_problemabusca_rejeita_inicial_invalido() -> None:
    objetivo = EstadoPuzzle(EstadoPuzzle.OBJETIVO)

    with pytest.raises(TypeError):
        ProblemaBusca(
            inicial=(1, 2, 3, 4, 0, 5, 6, 7, 8),  # type: ignore[arg-type]
            objetivo=objetivo,
        )


def test_problemabusca_rejeita_objetivo_invalido() -> None:
    inicial = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))

    with pytest.raises(TypeError):
        ProblemaBusca(
            inicial=inicial,
            objetivo=(1, 2, 3, 4, 5, 6, 7, 8, 0),  # type: ignore[arg-type]
        )


@pytest.mark.parametrize("custo_invalido", [0, -1, 1.5, True])
def test_problemabusca_rejeita_custo_passo_invalido(custo_invalido: object) -> None:
    inicial = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    objetivo = EstadoPuzzle(EstadoPuzzle.OBJETIVO)

    with pytest.raises(ValueError):
        ProblemaBusca(
            inicial=inicial,
            objetivo=objetivo,
            custo_passo=custo_invalido,  # type: ignore[arg-type]
        )


def test_problemabusca_rejeita_objetivo_que_nao_eh_objetivo() -> None:
    inicial = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    nao_objetivo = EstadoPuzzle((1, 2, 3, 4, 5, 6, 7, 0, 8))

    with pytest.raises(ValueError):
        ProblemaBusca(inicial=inicial, objetivo=nao_objetivo)
