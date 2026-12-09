class Cuenta:

    def __init__(self, nombre, saldo_actual):
        self.nombre = nombre
        self.saldo_actual = saldo_actual

    def depositar(self, deposito):

        if deposito <= 0:
            raise MontoInvalidoError ("Depositar mayor a 0")

        self.saldo_actual = self.saldo_actual + deposito
        return self.saldo_actual
    
    def extraer(self, monto):

        if monto <= 0:
            raise MontoInvalidoError ("Extraer más jeje")
        
        if monto > self.saldo_actual:
            raise SaldoInsuficienteError("Saldo insuficiente")


        self.saldo_actual = self.saldo_actual - monto
        return self.saldo_actual   
    
    def interes_mensual(self):
        return 0
    
class CajaAhorro(Cuenta):

    def __init__(self, nombre, saldo_actual, tasa):
        super().__init__(nombre, saldo_actual)
        self.tasa = tasa 

    def interes_mensual(self):  #No uso variable porque solo quiero calcular el interes mensual.

        if self.saldo_actual >= 100:
            return self.saldo_actual *  self.tasa
        return 0

class CuentaCorriente(Cuenta):

    def __init__(self, nombre, saldo_actual, comision_base, cheques):

        super().__init__(nombre, saldo_actual)
        self.comision_base = comision_base
        self.cheques = cheques

    def interes_mensual(self): #interes mensual negativo: paga 200 por cada  [] + paga comision base.
      
        return -((len(self.cheques) * 200) + self.comision_base)


class Banco():

    def __init__(self):
        self.cuentas = []

    def abrir_cuenta(self, cuenta): #cuenta puede ser cuenta, caja de ahorro o cuenta corriente.
        self.cuentas.append(cuenta)    

    def patrimonio_total(self):

        total = 0
        for x in self.cuentas:
            total = total + x.saldo_actual
        return total 
    

def cuentas_en_rojo(cuentas):
    return list(filter(lambda cuenta: cuenta.saldo_actual < 0, cuentas))


def crear_ajuste(porcentaje):
    return lambda cuenta: cuenta.saldo_actual * (1 + porcentaje / 100)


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

    cuenta1 = Cuenta("Facundo", 500)
    cuenta2 = Cuenta("Mati", 1000)

    # Extraer de más
    try:
        cuenta1.extraer(600)
    except SaldoInsuficienteError as e:
        print("Error:", e)

    # Depositar un monto inválido
    try:
        cuenta1.depositar(0)
    except MontoInvalidoError as e:
        print("Error:", e)

    # Transferencia con saldo insuficiente
    try:
        transferir(cuenta1, cuenta2, 700)
    except SaldoInsuficienteError as e:
        print("Error:", e)

    print("Saldo cuenta1:", cuenta1.saldo_actual)
    print("Saldo cuenta2:", cuenta2.saldo_actual)


if __name__ == "__main__":
    main()            
    

        