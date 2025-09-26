#samuel puerto 3203084
class Recurso:
    def __init__(self, nombre):
        self.nombre = nombre
        self.disponible = True

    def reservar(self):
        if self.disponible:
            self.disponible = False
            print("Recurso reservado:", self.nombre)
        else:
            print("No disponible")

r1 = Recurso("Sala de reuniones")
r1.reservar()
r1.reservar()
