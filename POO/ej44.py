#samuel puerto 3203084
class Accion:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def cambiar_precio(self, nuevo):
        self.precio = nuevo

a = Accion("Alistante", 100)
a.cambiar_precio(120)
print(a.nombre, "nuevo precio:", a.precio)
