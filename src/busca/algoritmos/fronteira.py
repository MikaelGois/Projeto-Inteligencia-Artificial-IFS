"""Estruturas de armazenamento dos nós aguardando expansão."""

from abc import ABC, abstractmethod
from collections import deque
from heapq import heappop, heappush
from itertools import count
from typing import Generic, TypeVar

T = TypeVar("T")


class Fronteira(ABC, Generic[T]):
    """Interface comum das estruturas de fronteira."""

    @abstractmethod
    def inserir(self, no: T, prioridade: float = 0) -> None:
        """Insere um elemento na fronteira."""

    @abstractmethod
    def remover(self) -> T:
        """Remove o próximo elemento segundo a política da fronteira."""

    @abstractmethod
    def vazia(self) -> bool:
        """Informa se a fronteira está vazia."""

    @abstractmethod
    def tamanho(self) -> int:
        """Retorna a quantidade de elementos armazenados."""


class FronteiraFila(Fronteira[T]):
    """Fila FIFO: primeiro a entrar, primeiro a sair."""

    def __init__(self) -> None:
        self._elementos = deque()

    def inserir(self, no: T, prioridade: float = 0) -> None:
        self._elementos.append(no)

    def remover(self) -> T:
        if self.vazia():
            raise IndexError("Não é possível remover de uma fronteira vazia.")
        return self._elementos.popleft()

    def vazia(self) -> bool:
        return not self._elementos

    def tamanho(self) -> int:
        return len(self._elementos)


class FronteiraPilha(Fronteira[T]):
    """Pilha LIFO: último a entrar, primeiro a sair."""

    def __init__(self) -> None:
        self._elementos = []

    def inserir(self, no: T, prioridade: float = 0) -> None:
        self._elementos.append(no)

    def remover(self) -> T:
        if self.vazia():
            raise IndexError("Não é possível remover de uma fronteira vazia.")
        return self._elementos.pop()

    def vazia(self) -> bool:
        return not self._elementos

    def tamanho(self) -> int:
        return len(self._elementos)


class FronteiraPrioridade(Fronteira[T]):
    """Fila de prioridade mínima, estável em caso de empate."""

    def __init__(self) -> None:
        self._heap: list[tuple[float, int, T]] = []
        self._contador = count()

    def inserir(self, no: T, prioridade: float = 0) -> None:
        heappush(self._heap, (prioridade, next(self._contador), no))

    def remover(self) -> T:
        if self.vazia():
            raise IndexError("Não é possível remover de uma fronteira vazia.")
        return heappop(self._heap)[2]

    def vazia(self) -> bool:
        return not self._heap

    def tamanho(self) -> int:
        return len(self._heap)
