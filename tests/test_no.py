from dataclasses import FrozenInstanceError
import pytest

from busca.dominio.no import No
from busca.dominio.puzzle import EstadoPuzzle


def test_no_raiz_valores_padrao() -> None:
    estado = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    raiz = No(estado=estado)

    assert raiz.estado == estado
    assert raiz.pai is None
    assert raiz.acao is None
    assert raiz.g == 0


def test_no_caminho_apenas_raiz() -> None:
    estado = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    raiz = No(estado=estado)

    assert raiz.caminho() == [estado]


def test_no_caminho_multiplos_niveis_ordem_raiz_ate_folha() -> None:
    e0 = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    e1 = EstadoPuzzle((1, 2, 3, 4, 5, 0, 6, 7, 8))
    e2 = EstadoPuzzle((1, 2, 3, 4, 5, 8, 6, 7, 0))

    n0 = No(estado=e0)
    n1 = No(estado=e1, pai=n0, acao="DIREITA", g=1)
    n2 = No(estado=e2, pai=n1, acao="BAIXO", g=2)

    assert n2.caminho() == [e0, e1, e2]


def test_no_caminho_nao_altera_cadeia_entre_chamadas() -> None:
    e0 = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    e1 = EstadoPuzzle((1, 2, 3, 4, 5, 0, 6, 7, 8))

    n0 = No(estado=e0)
    n1 = No(estado=e1, pai=n0, acao="DIREITA", g=1)

    assert n1.caminho() == [e0, e1]
    assert n1.caminho() == [e0, e1]


def test_no_rejeita_estado_invalido() -> None:
    with pytest.raises(TypeError):
        No(estado=(1, 2, 3, 4, 0, 5, 6, 7, 8))  # type: ignore[arg-type]


def test_no_rejeita_pai_invalido() -> None:
    estado = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))

    with pytest.raises(TypeError):
        No(estado=estado, pai=estado)  # type: ignore[arg-type]


@pytest.mark.parametrize("g_invalido", [-1, 1.5, True])
def test_no_rejeita_g_invalido(g_invalido: object) -> None:
    estado = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))

    with pytest.raises(ValueError):
        No(estado=estado, g=g_invalido)  # type: ignore[arg-type]


def test_no_imutavel_rejeita_atribuicao() -> None:
    estado = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    no = No(estado=estado)

    with pytest.raises(FrozenInstanceError):
        no.g = 5  # type: ignore[misc]


def test_no_acoes_raiz_retorna_lista_vazia() -> None:
    estado = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    raiz = No(estado=estado)

    assert raiz.acoes() == []


def test_no_acoes_multiplos_niveis_ordem_raiz_ate_folha() -> None:
    e0 = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    e1 = EstadoPuzzle((1, 2, 3, 4, 5, 0, 6, 7, 8))
    e2 = EstadoPuzzle((1, 2, 3, 4, 5, 8, 6, 7, 0))

    n0 = No(estado=e0)
    n1 = No(estado=e1, pai=n0, acao="DIREITA", g=1)
    n2 = No(estado=e2, pai=n1, acao="BAIXO", g=2)

    assert n2.acoes() == ["DIREITA", "BAIXO"]
