from exercicio4 import calcular_bonus

def test_bom():
    assert calcular_bonus(1000, "Bom") == 100.0

def test_excelente():
    assert calcular_bonus(1000, "Excelente") == 200.0

def test_regular():
    assert calcular_bonus(1000, "Regular") == 20.0

def test_ruim():
    assert calcular_bonus(1000, "Ruim") == 0.0

def test_avaliacao_invalida():
    assert calcular_bonus(1000, "Mais ou Menos") == 0.0

def test_salario_negativo():
    assert calcular_bonus(-1000, "Excelente") == 0.0