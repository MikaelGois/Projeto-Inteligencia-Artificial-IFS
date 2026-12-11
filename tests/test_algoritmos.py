"""Testes dos algoritmos usando um domínio pequeno e independente."""

from dataclasses import dataclass

import pytest
import sys
import types

from busca.algoritmos import (
    BuscaAEstrela, BuscaCustoUniforme, BuscaLargura, BuscaProfundidade,
    FronteiraFila, FronteiraPilha, FronteiraPrioridade,
)


@dataclass(frozen=True)
class EstadoTeste:
    nome: str
    grafo: dict

    def chave(self):
        return (self.nome,)

    def eh_objetivo(self):
        return self.nome == "G"

    def sucessores(self):
        return [(EstadoTeste(destino, self.grafo), acao)
                for destino, acao in self.grafo.get(self.nome, [])]


class NoTeste:
    def __init__(self, estado, pai=None, acao=None, g=0):
        self.estado, self.pai, self.acao, self.g = estado, pai, acao, g

    def caminho(self):
        caminho = []
        atual = self
        while atual is not None:
            caminho.append(atual.estado)
            atual = atual.pai
        return list(reversed(caminho))


@pytest.fixture
def dominio(monkeypatch):
    modulo_no = types.ModuleType("busca.dominio.no")
    modulo_no.No = NoTeste
    monkeypatch.setitem(sys.modules, "busca.dominio.no", modulo_no)
    grafo = {
        "S": [("A", "SA"), ("B", "SB")],
        "A": [("G", "AG")],
        "B": [("G", "BG")],
        "G": [],
    }
    return EstadoTeste("S", grafo)


def test_fronteira_fila_comporta_fifo():
    f = FronteiraFila()
    for n in (1, 2, 3):
        f.inserir(n)
    assert [f.remover(), f.remover(), f.remover()] == [1, 2, 3]


def test_fronteira_pilha_comporta_lifo():
    f = FronteiraPilha()
    for n in (1, 2, 3):
        f.inserir(n)
    assert [f.remover(), f.remover(), f.remover()] == [3, 2, 1]


def test_fronteira_prioridade_remove_menor_prioridade():
    f = FronteiraPrioridade()
    f.inserir("mais caro", 9)
    f.inserir("mais barato", 2)
    assert f.remover() == "mais barato"


@pytest.mark.parametrize("classe", [BuscaLargura, BuscaProfundidade, BuscaCustoUniforme])
def test_buscas_sem_heuristica_encontram_objetivo(dominio, classe):
    modulo_no = sys.modules["busca.dominio.no"]
    modulo_no.No = NoTeste
    resultado = classe().buscar(type("Problema", (), {
        "inicial": dominio, "custo_passo": 1
    })())
    assert resultado.encontrou_solucao
    assert resultado.custo == 2
    assert resultado.nos_gerados >= 1


def test_a_estrela_com_heuristica_zero_encontra_objetivo(dominio):
    modulo_no = sys.modules["busca.dominio.no"]
    modulo_no.No = NoTeste
    heuristica = type("HeuristicaZero", (), {"h": lambda self, estado: 0})()
    resultado = BuscaAEstrela(heuristica).buscar(type("Problema", (), {
        "inicial": dominio, "custo_passo": 1
    })())
    assert resultado.encontrou_solucao
    assert resultado.custo == 2


def test_fronteira_vazia_lanca_index_error():
    with pytest.raises(IndexError):
        FronteiraFila().remover()
