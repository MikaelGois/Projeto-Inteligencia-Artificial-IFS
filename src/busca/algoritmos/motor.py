"""Motor abstrato que concentra o fluxo comum dos algoritmos de busca."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from time import perf_counter
from typing import Any

from busca.algoritmos.fronteira import Fronteira


@dataclass
class ResultadoBusca:
    """Resultado e métricas de uma execução de busca."""

    caminho: list[Any]
    custo: int | float
    nos_expandidos: int
    nos_gerados: int
    fronteira_maxima: int
    tempo: float

    @property
    def encontrou_solucao(self) -> bool:
        return bool(self.caminho)


class MotorBusca(ABC):
    """Template method para busca em espaço de estados."""

    def __init__(self, fronteira: Fronteira | None = None) -> None:
        self.fronteira = fronteira

    @abstractmethod
    def _criar_fronteira(self) -> Fronteira:
        """Cria a estrutura adequada ao algoritmo."""

    @abstractmethod
    def prioridade(self, no: Any) -> float:
        """Calcula a prioridade de expansão do nó."""

    def _inserir(self, no: Any) -> None:
        if isinstance(self.fronteira, _FronteiraComPrioridade):
            self.fronteira.inserir(no, self.prioridade(no))
        else:
            self.fronteira.inserir(no)

    def _criar_no_raiz(self, estado: Any) -> Any:
        """Cria No usando a assinatura definida no UML: estado, pai, ação, g."""
        from busca.dominio.no import No
        return No(estado=estado, pai=None, acao=None, g=0)

    @staticmethod
    def _chave(estado: Any) -> tuple:
        return estado.chave()

    @staticmethod
    def _caminho(no: Any) -> list[Any]:
        return no.caminho()

    def buscar(self, problema: Any) -> ResultadoBusca:
        """Executa a busca e devolve caminho, custo e métricas."""
        inicio = perf_counter()
        self.fronteira = self._criar_fronteira()
        raiz = self._criar_no_raiz(problema.inicial)
        self._inserir(raiz)

        melhor_g = {self._chave(raiz.estado): 0}
        expandidos: set[tuple] = set()
        nos_expandidos = 0
        nos_gerados = 1
        fronteira_maxima = 1

        while not self.fronteira.vazia():
            atual = self.fronteira.remover()
            chave_atual = self._chave(atual.estado)

            # Descarta entradas antigas da fila de prioridade.
            if atual.g != melhor_g.get(chave_atual):
                continue
            if chave_atual in expandidos:
                continue

            if atual.estado.eh_objetivo():
                caminho = self._caminho(atual)
                return ResultadoBusca(
                    caminho=caminho,
                    custo=atual.g,
                    nos_expandidos=nos_expandidos,
                    nos_gerados=nos_gerados,
                    fronteira_maxima=fronteira_maxima,
                    tempo=perf_counter() - inicio,
                )

            expandidos.add(chave_atual)
            nos_expandidos += 1

            for estado_sucessor, acao in atual.estado.sucessores():
                custo_passo = problema.custo_passo
                novo_g = atual.g + custo_passo
                chave = self._chave(estado_sucessor)

                if chave in expandidos and novo_g >= melhor_g.get(chave, float("inf")):
                    continue
                if novo_g >= melhor_g.get(chave, float("inf")):
                    continue

                from busca.dominio.no import No
                filho = No(
                    estado=estado_sucessor,
                    pai=atual,
                    acao=acao,
                    g=novo_g,
                )
                melhor_g[chave] = novo_g
                self._inserir(filho)
                nos_gerados += 1

            fronteira_maxima = max(fronteira_maxima, self.fronteira.tamanho())

        return ResultadoBusca(
            caminho=[],
            custo=float("inf"),
            nos_expandidos=nos_expandidos,
            nos_gerados=nos_gerados,
            fronteira_maxima=fronteira_maxima,
            tempo=perf_counter() - inicio,
        )


# Evita acoplar o motor a uma implementação específica além da interface.
from busca.algoritmos.fronteira import FronteiraPrioridade as _FronteiraComPrioridade
