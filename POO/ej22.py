#samuel puerto 3203084
class Usuario:
    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.tipo = tipo

    def mostrar(self):
        print(self.nombre, "es", self.tipo)

u1 = Usuario("ivan", "Administrador")
u2 = Usuario("harol", "Cliente")
u3 = Usuario("jona", "Moderador")

u1.mostrar()
u2.mostrar()
u3.mostrar()
