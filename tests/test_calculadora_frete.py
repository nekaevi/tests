import pytest
from frete.calculadora_frete import CalculadoraFrete
from frete.exceptions import FreteInvalidoError


@pytest.fixture
def calc():
    return CalculadoraFrete()


# ----------------- Sudeste -----------------
def test_calculo_sudeste_peso_1kg(calc):
    result = calc.calcular(1.0, "Sudeste")
    assert result == 10.00


def test_calculo_sudeste_acima_1kg(calc):
    result = calc.calcular(1.5, "sudeste")
    assert result == 11.00  # 10 + (0.5 * 2)


# ----------------- Sul -----------------
def test_calculo_sul_peso_1kg(calc):
    result = calc.calcular(1.0, "Sul")
    assert result == 15.00


def test_calculo_sul_acima_1kg(calc):
    result = calc.calcular(2.0, "sul")
    assert result == 17.50  # 15 + (1 * 2.5)


# ----------------- Centro-Oeste -----------------
def test_calculo_centro_oeste_1kg(calc):
    result = calc.calcular(1.0, "Centro-Oeste")
    assert result == 20.00


def test_calculo_centro_oeste_acima_1kg(calc):
    result = calc.calcular(3.0, "centro-oeste")
    assert result == 26.00  # 20 + (2 * 3)


# ----------------- Outras Regiões -----------------
def test_calculo_outras_regioes(calc):
    result = calc.calcular(1.2, "Nordeste")
    assert result == 31.00  # 30 + (0.2 * 5)


# ----------------- Erros -----------------
@pytest.mark.parametrize("peso", [0, -1, None])
def test_erro_peso_invalido(calc, peso):
    with pytest.raises(FreteInvalidoError):
        calc.calcular(peso, "Sudeste")


@pytest.mark.parametrize("regiao", ["", None, "   "])
def test_erro_regiao_invalida(calc, regiao):
    with pytest.raises(FreteInvalidoError):
        calc.calcular(1.0, regiao)
