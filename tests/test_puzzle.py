import pytest

from busca.dominio.estado import Estado
from busca.dominio.puzzle import EstadoPuzzle


def test_estado_abstrato_nao_pode_ser_instanciado() -> None:
    with pytest.raises(TypeError):
        Estado()  # type: ignore[abstract]


def test_estado_subclasse_incompleta_nao_pode_ser_instanciada() -> None:
    class EstadoIncompleto(Estado):
        def chave(self) -> tuple[int, ...]:
            return ()

        def eh_objetivo(self) -> bool:
            return False

    with pytest.raises(TypeError):
        EstadoIncompleto()  # type: ignore[abstract]


def test_estadopuzzle_herda_de_estado() -> None:
    estado = EstadoPuzzle(EstadoPuzzle.OBJETIVO)
    assert isinstance(estado, Estado)
    

def test_estadopuzzle_sucessores_quantidade_canto_borda_centro() -> None:
    canto = EstadoPuzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))
    borda = EstadoPuzzle((1, 0, 2, 3, 4, 5, 6, 7, 8))
    centro = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))

    assert len(canto.sucessores()) == 2
    assert len(borda.sucessores()) == 3
    assert len(centro.sucessores()) == 4


def test_estadopuzzle_sucessores_direcoes_centro() -> None:
    centro = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    esperado = {
        "CIMA": EstadoPuzzle((1, 0, 3, 4, 2, 5, 6, 7, 8)),
        "BAIXO": EstadoPuzzle((1, 2, 3, 4, 7, 5, 6, 0, 8)),
        "ESQUERDA": EstadoPuzzle((1, 2, 3, 0, 4, 5, 6, 7, 8)),
        "DIREITA": EstadoPuzzle((1, 2, 3, 4, 5, 0, 6, 7, 8)),
    }

    obtido = {acao: sucessor for sucessor, acao in centro.sucessores()}

    assert obtido == esperado


def test_estadopuzzle_sucessores_canto_superior_esquerdo_exclui_cima_e_esquerda() -> None:
    canto = EstadoPuzzle((0, 1, 2, 3, 4, 5, 6, 7, 8))
    acoes = {acao for _, acao in canto.sucessores()}

    assert acoes == {"BAIXO", "DIREITA"}


def test_estadopuzzle_sucessores_preservam_conjunto_de_pecas() -> None:
    pai = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    pecas_esperadas = set(pai.chave())

    for sucessor, _ in pai.sucessores():
        assert len(sucessor.chave()) == 9
        assert set(sucessor.chave()) == pecas_esperadas


def test_estadopuzzle_sucessores_nao_altera_estado_original() -> None:
    estado = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    chave_antes = estado.chave()

    sucessores = estado.sucessores()

    assert estado.chave() == chave_antes
    assert all(sucessor is not estado for sucessor, _ in sucessores)
    assert estado == EstadoPuzzle(chave_antes)


def test_estadopuzzle_chave_igual_para_tabuleiros_iguais() -> None:
    a = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    b = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))

    assert a.chave() == b.chave()


def test_estadopuzzle_igualdade_entre_estados() -> None:
    a = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    b = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    c = EstadoPuzzle((1, 2, 3, 4, 5, 0, 6, 7, 8))

    assert (a == b) is True
    assert (a == c) is False


def test_estadopuzzle_deduplica_em_set() -> None:
    a = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    b = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))

    visitados = {a, b}

    assert len(visitados) == 1
    assert a in visitados
    assert b in visitados


def test_estadopuzzle_funciona_como_chave_de_dict() -> None:
    a = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    b = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))

    custos = {a: 3}

    assert custos[b] == 3


def test_estadopuzzle_nao_eh_igual_a_tupla() -> None:
    tupla = (1, 2, 3, 4, 0, 5, 6, 7, 8)
    estado = EstadoPuzzle(tupla)

    assert (estado == tupla) is False


def test_estadopuzzle_eh_objetivo_somente_no_objetivo() -> None:
    objetivo = EstadoPuzzle(EstadoPuzzle.OBJETIVO)
    outro = EstadoPuzzle((1, 2, 3, 4, 5, 6, 7, 0, 8))

    assert objetivo.eh_objetivo() is True
    assert outro.eh_objetivo() is False


def test_estadopuzzle_construtor_rejeita_lista() -> None:
    with pytest.raises(TypeError):
        EstadoPuzzle([1, 2, 3, 4, 5, 6, 7, 8, 0])  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "tabuleiro_invalido",
    [
        (1, 2, 3, 4, 5, 6, 7, 8),       # 8 posições
        (1, 1, 2, 3, 4, 5, 6, 7, 8),    # valor repetido
        (1.0, 2, 3, 4, 5, 6, 7, 8, 0),  # float
    ],
)
def test_estadopuzzle_construtor_rejeita_valores_invalidos(
    tabuleiro_invalido: object,
) -> None:
    with pytest.raises(ValueError):
        EstadoPuzzle(tabuleiro_invalido)  # type: ignore[arg-type]

def test_estadopuzzle_sucessores_diferem_em_exatamente_duas_posicoes() -> None:
    pai = EstadoPuzzle((1, 2, 3, 4, 0, 5, 6, 7, 8))
    chave_pai = pai.chave()

    for sucessor, _ in pai.sucessores():
        diferencas = sum(
            a != b for a, b in zip(chave_pai, sucessor.chave(), strict=True)
        )
        assert diferencas == 2