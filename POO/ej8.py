#samuel puerto 3203084
class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    
    def aplicar_descuento(self, porcentaje):
        self.precio -= self.precio * (porcentaje / 100)

p = Producto("011", "Camisa shein", 50, 10)
p.aplicar_descuento(10)
print("Precio con descuento:", p.precio)
