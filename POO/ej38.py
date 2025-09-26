#samuel puerto 3203084
class Habitacion:
    def __init__(self, numero):
        self.numero = numero
        self.disponible = True

    def reservar(self):
        if self.disponible:
            self.disponible = False
            print("Habitación", self.numero, "reservada ")
        else:
            print("Habitación", self.numero, "ocupada ")

class Hotel:
    def __init__(self, nombre):
        self.nombre = nombre
        self.habitaciones = [Habitacion(i) for i in range(1, 4)]

h = Hotel("Hotel bogota")
h.habitaciones[0].reservar()
h.habitaciones[0].reservar()
