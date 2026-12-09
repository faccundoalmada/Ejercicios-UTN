class Cuenta:

    def __init__(self, titular, saldo_actual):
        self.titular = titular
        self.saldo_actual = saldo_actual

    def depositar(self, monto):
        if monto <= 0:
            raise MontoInvalidoError("Monto inválido")
        self.saldo_actual = self.saldo_actual + monto

    def extraer(self, monto):
        if monto <= 0:
            raise MontoInvalidoError("Monto Invalido")
        if monto > self.saldo_actual:
            raise SaldoInsuficienteError("Saldo insuficiente")
        self.saldo_actual = self.saldo_actual - monto    

    def interes_mensual(self):
        return 0    



class CajaAhorro(Cuenta):

    def __init__(self, titular, saldo_actual, tasa):
        super().__init__(titular, saldo_actual) 
        self.tasa = tasa

    def interes_mensual(self):
        if self.saldo_actual >= 100000:
            return self.saldo_actual * self.tasa
        return 0         

class CuentaCorriente(Cuenta):

    def __init__(self, titular, saldo_actual, comision_base, cheques):
        super().__init__(titular, saldo_actual)    
        self.comision_base = comision_base
        self.cheques = cheques

    def interes_mensual(self):
        return -(self.comision_base + 200 * len(self.cheques))


class Banco:

    def __init__(self):
        self.cuentas = []

    def abrir_cuenta(self, cuenta):
        self.cuentas.append(cuenta)    

    def patrimonio_total(self):
        return sum(x.saldo_actual for x in self.cuentas)    


def cuentas_en_rojo(cuentas):
    return list(map(lambda x : x.titular,filter(lambda x : x.saldo_actual < 0, cuentas)))  

def crear_ajuste(porcentaje):
    return lambda x : x.saldo_actual * (1 + porcentaje / 100)

def todas_con_fondos(cuentas):
    return all(x.saldo_actual > 0 for x in cuentas)  

def hay_cuenta_rica(cuentas, tope):
    return any(x.saldo_actual > tope for x in cuentas)

def transferir(origen, destino, monto):
    origen.extraer(monto)
    destino.depositar(monto)

class SaldoInsuficienteError(Exception):
    pass

class MontoInvalidoError(Exception):
    pass


def main():

    c1 = CajaAhorro("Ana", 150000, 0.05)
    c2 = CajaAhorro("Beto", 50000, 0.05)
    c3 = CuentaCorriente("Caro", 200000, 1000, ["001", "002"])
    c4= CuentaCorriente("Dani", -5000, 1000, [])

    cuentas = [c1, c2, c3, c4]

    banco = Banco()
    for x in cuentas:
        banco.abrir_cuenta(x)

    for x in cuentas:
        print(x.titular, x.interes_mensual())

    print("Patrimonio:", banco.patrimonio_total())   

    try:
        c1.extraer(159000)
    except SaldoInsuficienteError as e:
        print("Error: ", e) 

    try:
        c2.depositar(-5000)
    except MontoInvalidoError as e:
        print("Error: ", e)             


    
    

if __name__ == ("__main__"):
    main()