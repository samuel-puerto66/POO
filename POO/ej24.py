#samuel puerto 3203084
class CuentaBanco:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto

    def retirar(self, monto):
        self.saldo -= monto

class CuentaAhorros(CuentaBanco):
    def interes(self):
        self.saldo += self.saldo * 0.05

class CuentaCorriente(CuentaBanco):
    def sobregiro(self, monto):
        self.saldo -= monto

a = CuentaAhorros(100)
a.interes()
print("Ahorros:", a.saldo)

c = CuentaCorriente(50)
c.sobregiro(30)
print("Corriente:", c.saldo)
