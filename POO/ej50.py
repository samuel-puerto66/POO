#samuel puerto 3203084
class Avatar:
    def __init__(self, nombre):
        self.nombre = nombre

    def mover(self, lugar):
        print(self.nombre, "se mueve a", lugar)

a = Avatar("Jugador1")
a.mover("Virtual city")
