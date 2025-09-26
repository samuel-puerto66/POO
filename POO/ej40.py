#samuel puerto 3203084
class Curso:
    def __init__(self, nombre):
        self.nombre = nombre
        self.lecciones = []

    def agregar_leccion(self, leccion):
        self.lecciones.append(leccion)

class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.progreso = []

    def completar_leccion(self, leccion):
        self.progreso.append(leccion)

c = Curso("Python")
c.agregar_leccion("Variables")
c.agregar_leccion("Bucles")

e = Estudiante("Baracaldo")
e.completar_leccion("Variables")

print("Curso:", c.nombre)
print("Lecciones:", c.lecciones)
print("Progreso de", e.nombre, ":", e.progreso)
