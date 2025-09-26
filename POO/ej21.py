#samuel puerto 3203084
class ProductoCarrito:
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

class CarritoCompras:
    def __init__(self):
        self.productos = []

    def agregar(self, producto):
        self.productos.append(producto)

    def total(self):
        t = 0
        for p in self.productos:
            t += p.precio * p.cantidad
        return t

c = CarritoCompras()
c.agregar(ProductoCarrito("Pan", 3, 2))
c.agregar(ProductoCarrito("Leche", 4, 1))
print("Total:", c.total())
