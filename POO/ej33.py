#samuel puerto 3203084
class Pedido:
    def __init__(self, cliente, producto):
        self.cliente = cliente
        self.producto = producto
        self.estado = "Pendiente"

    def completar(self):
        self.estado = "Completado"

p = Pedido("Carlos", "tableta iphone")
print("Pedido de", p.cliente, ":", p.producto, "-", p.estado)
p.completar()
print("Estado final:", p.estado)
