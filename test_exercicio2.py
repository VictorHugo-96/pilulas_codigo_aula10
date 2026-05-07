from exercicio2 import calcular_frete

def test_peso_zero():
    assert calcular_frete(0) == 0.0

def test_peso_negativo():
    assert calcular_frete(-10) == 0.0

def test_peso_1():
    assert calcular_frete(1.0) == 5.0

def test_peso_1_01():
    assert calcular_frete(1.01) == 10.0

def test_peso_5():
    assert calcular_frete(5.0) == 10.0

def test_peso_5_01():
    assert calcular_frete(5.01) == 18.0