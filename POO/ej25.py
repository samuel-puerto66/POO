#samuel puerto 3203084
class Producto:
    def __init__(self, nombre, stock):
        self.nombre = nombre
        self.stock = stock

class Inventario:
    def __init__(self):
        self.lista = []

    def agregar(self, producto):
        self.lista.append(producto)

    def mostrar(self):
        for p in self.lista:
            print(p.nombre, ":", p.stock)

inv = Inventario()
inv.agregar(Producto("Manzanas", 10))
inv.agregar(Producto("Peras", 5))
inv.mostrar()
