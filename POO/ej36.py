#samuel puerto 3203084
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class Carrito:
    def __init__(self):
        self.items = []

    def agregar(self, producto):
        self.items.append(producto)

    def total(self):
        return sum(p.precio for p in self.items)

u = Usuario("Carlos")
p1 = Producto("Camiseta", 20)
p2 = Producto("Tenis", 50)

c = Carrito()
c.agregar(p1)
c.agregar(p2)

print("Usuario:", u.nombre)
print("Total a pagar:", c.total())
