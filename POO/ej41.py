#samuel puerto 3203084
class Cuenta:
    def __init__(self, dueño, saldo=0):
        self.dueño = dueño
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto

    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
        else:
            print("insuficientes")

c = Cuenta("Ivan", 100)
c.depositar(50)
c.retirar(30)
print("Saldo final:", c.saldo)
