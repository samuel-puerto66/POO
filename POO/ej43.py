#samuel puerto 3203084
class Producto:
    def __init__(self, nombre, stock):
        self.nombre = nombre
        self.stock = stock

    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
        else:
            print("No hay suficiente stock")

p = Producto("Iphone 17 pro max", 5)
p.vender(2)
print("Stock restante:", p.stock)
