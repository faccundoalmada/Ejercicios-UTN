from clase import *
import pytest
def test_deposito():

    cuenta1 = Cuenta("Facundo", 500)
    assert cuenta1.depositar(100) == 600

def test_extraer():
    cuenta2 = Cuenta("Facundo", 500)
    assert cuenta2.extraer(200) == 300

def test_cajaAhorro():
    cajaAhorro1 = CajaAhorro("Lautaro", 1000, 0.05)
    assert cajaAhorro1.interes_mensual() == 50

def test_cuentaCorriente():
    cuentaCorriente1 = CuentaCorriente("Mati", 1000, 200, ["cheque1", "cheque2"])
    assert cuentaCorriente1.interes_mensual() == -600    

def test_banco_vacio():
    banco = Banco()    
    assert banco.cuentas == []

def test_banco_agregado():

    cuenta2 = Cuenta("Facundo", 500)
    assert cuenta2.extraer(200) == 300

    cajaAhorro1 = CajaAhorro("Lautaro", 1000, 0.05)
    assert cajaAhorro1.interes_mensual() == 50

    cuentaCorriente1 = CuentaCorriente("Mati", 1000, 200, ["cheque1", "cheque2"])
    assert cuentaCorriente1.interes_mensual() == -600    


    banco = Banco()
    banco.abrir_cuenta(cuenta2)
    banco.abrir_cuenta(cajaAhorro1)
    banco.abrir_cuenta(cuentaCorriente1)
    assert banco.patrimonio_total() == 2300 #Extraje 200 antes

def test_cuentas_en_rojo():

    cuenta1 = Cuenta("Facundo", 1000)
    cuenta2 = Cuenta("Mati", -500)
    cuenta3 = CajaAhorro("Juan", -100, 0.05)
    cuenta4 = CuentaCorriente("Ana", 200, 300, [])

    cuentas = [cuenta1, cuenta2, cuenta3, cuenta4]

    assert cuentas_en_rojo(cuentas) == [cuenta2, cuenta3]

def test_extraer_saldo_insuficiente():

    cuenta = Cuenta("Facundo", 500)

    with pytest.raises(SaldoInsuficienteError):
        cuenta.extraer(600)

def test_monto_mas():

    cuenta = Cuenta("Facundo", 900)

    with pytest.raises(MontoInvalidoError):
        cuenta.extraer(-500)