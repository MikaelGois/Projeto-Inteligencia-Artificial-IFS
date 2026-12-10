"""Testes do esqueleto do projeto (Entrega 1)."""

from busca.app.cli import TABULEIRO_INICIAL


def test_tabuleiro_inicial_tem_nove_celulas() -> None:
    assert len(TABULEIRO_INICIAL) == 9


def test_tabuleiro_inicial_contem_pecas_de_zero_a_oito() -> None:
    assert sorted(TABULEIRO_INICIAL) == list(range(9))
