#samuel puerto 3203084
class Paquete:
    def __init__(self, destino):
        self.destino = destino
        self.entregado = False

    def entregar(self):
        self.entregado = True

p = Paquete("Bogotá")
p.entregar()
print("Paquete a", p.destino, "entregado:", p.entregado)
