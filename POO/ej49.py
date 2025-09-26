#samuel puerto 3203084
class Neurona:
    def __init__(self, valor):
        self.valor = valor

    def activar(self):
        return self.valor * 2

n = Neurona(5)
print("Resultado de activación:", n.activar())
