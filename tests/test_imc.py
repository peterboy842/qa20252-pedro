import pytest
from imc_calculator.imc import CalculadoraIMC

def test_calculo_imc_simples():
    peso = 70.0
    altura = 1.75
    esperado = 22.85714
    resultado = CalculadoraIMC.calcular_imc(peso, altura)
    assert resultado == pytest.approx(esperado, rel=1e-3)

def test_erro_peso_zero():
    with pytest.raises(ValueError) as excinfo:
        CalculadoraIMC.calcular_imc(0, 1.70)
    assert "Peso e Altura devem ser valores positivos" in str(excinfo.value)

def test_erro_peso_negativo():
    with pytest.raises(ValueError):
        CalculadoraIMC.calcular_imc(-10.0, 1.70)

def test_erro_altura_zero():
    with pytest.raises(ValueError):
        CalculadoraIMC.calcular_imc(70.0, 0.0)

def test_erro_altura_negativa():
    with pytest.raises(ValueError):
        CalculadoraIMC.calcular_imc(80, -1.70)

@pytest.mark.parametrize("imc_valor, classificacao_esperada", [
    (18.4, "Baixo peso"),
    (18.5, "Peso normal"),
    (24.9, "Peso normal"),
    (25.0, "Sobrepeso"),
    (29.9, "Sobrepeso"),
    (30.0, "Obesidade grau I"),
    (34.9, "Obesidade grau I"),
    (35.0, "Obesidade grau II (severa)"),
    (39.9, "Obesidade grau II (severa)"),
    (40.0, "Obesidade grau III (mórbida)"),
    (50.0, "Obesidade grau III (mórbida)"),
])
def test_classificacao_faixas(imc_valor, classificacao_esperada):
    resultado = CalculadoraIMC.classificar_imc(imc_valor)
    assert resultado == classificacao_esperada
