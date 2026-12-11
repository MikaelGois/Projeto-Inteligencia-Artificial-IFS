"""Testes da fronteira FIFO, inicialmente usando inteiros."""

import pytest

from busca.algoritmos.fronteira import Fronteira, FronteiraFila


def test_fronteira_fila_remove_na_ordem_fifo() -> None:
    fila = FronteiraFila[int]()
    fila.inserir(10)
    fila.inserir(20)
    fila.inserir(30)

    assert fila.remover() == 10
    assert fila.remover() == 20
    assert fila.remover() == 30


def test_fronteira_fila_inicia_vazia() -> None:
    fila = FronteiraFila[int]()

    assert fila.vazia()
    assert fila.tamanho() == 0


def test_fronteira_fila_atualiza_tamanho() -> None:
    fila = FronteiraFila[int]()
    fila.inserir(5)
    fila.inserir(8)

    assert fila.tamanho() == 2

    fila.remover()

    assert fila.tamanho() == 1


def test_fronteira_fila_fica_vazia_apos_remover_todos() -> None:
    fila = FronteiraFila[int]()
    fila.inserir(42)

    assert fila.remover() == 42
    assert fila.vazia()


def test_fronteira_fila_remover_vazia_lanca_erro() -> None:
    fila = FronteiraFila[int]()

    with pytest.raises(IndexError):
        fila.remover()


def test_fronteira_fila_implementa_classe_abstrata() -> None:
    fila = FronteiraFila[int]()

    assert isinstance(fila, Fronteira)
