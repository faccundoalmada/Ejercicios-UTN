import pytest
import main

def test_caja_ahorro_superior():
    ana = main.CajaAhorro("Ana", 150000, 0.05)
    assert ana.interes_mensual() == 7500

def test_caja_ahorro_inferior():
    beto = main.CajaAhorro("Beto", 50000, 0.05)
    assert beto.interes_mensual() == 0    

def test_cuenta_corriente():
    caro = main.CuentaCorriente("Caro", 200000, 1000, ["001", "002"])
    assert caro.interes_mensual() == -1400

def test_patrimonio_total():

    ana = main.CajaAhorro("Ana", 150000, 0.05)
    beto = main.CajaAhorro("Beto", 50000, 0.05)
    caro = main.CuentaCorriente("Caro", 200000, 1000, ["001", "002"])
    dani = main.CuentaCorriente("Dani", -5000, 1000, [])

    banco = main.Banco()
    cuentas = [ana, beto, caro, dani]

    for x in cuentas:
        banco.abrir_cuenta(x)
    assert banco.patrimonio_total() == 395000 


def test_crear_ajuste():
    ana = main.CajaAhorro("Ana", 150000, 0.05)
    ajuste = main.crear_ajuste(10)

    assert ajuste(ana) == 165000

def test_cuentas_rojo():

    ana = main.CajaAhorro("Ana", 150000, 0.05)
    beto = main.CajaAhorro("Beto", 50000, 0.05)
    caro = main.CuentaCorriente("Caro", 200000, 1000, ["001", "002"])
    dani = main.CuentaCorriente("Dani", -5000, 1000, [])
    
    cuentas = [ana, beto, caro, dani]

    assert main.cuentas_en_rojo(cuentas) == ["Dani"]

def test_todo_rojo():

    ana = main.CajaAhorro("Ana", 150000, 0.05)
    beto = main.CajaAhorro("Beto", 50000, 0.05)
    caro = main.CuentaCorriente("Caro", 200000, 1000, ["001", "002"])
    dani = main.CuentaCorriente("Dani", -5000, 1000, [])
        
    cuentas = [ana, beto, caro, dani]

    assert main.todas_con_fondos(cuentas) == False

def test_cuenta_rica():

    
    ana = main.CajaAhorro("Ana", 150000, 0.05)
    beto = main.CajaAhorro("Beto", 50000, 0.05)
    caro = main.CuentaCorriente("Caro", 200000, 1000, ["001", "002"])
    dani = main.CuentaCorriente("Dani", -5000, 1000, [])
        
    cuentas = [ana, beto, caro, dani]

    assert main.hay_cuenta_rica(cuentas, 100000) == True

def test_entraer():
    ana = main.CajaAhorro("Ana", 150000, 0.05) 
    with pytest.raises(main.SaldoInsuficienteError):
        ana.extraer(999999)

def test_depositar():
    ana = main.CajaAhorro("Ana", 150000, 0.05)
    with pytest.raises(main.MontoInvalidoError):
        ana.depositar(-100)
