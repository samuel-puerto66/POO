#samuel puerto 3203084
class CuentaBanco:
    def __init__(self, saldo=0):
        self.__saldo = saldo
    
    def depositar(self, monto):
        self.__saldo += monto
    
    def retirar(self, monto):
        if monto <= self.__saldo:
            self.__saldo -= monto
        else:
            print("insuficientes")
    
    def consultar_saldo(self):
        print(f"Saldo actual: {self.__saldo}")

cuenta = CuentaBanco()
cuenta.depositar(100)
cuenta.retirar(50)
cuenta.consultar_saldo()
