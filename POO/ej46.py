#samuel puerto 3203084
class Freelancer:
    def __init__(self, nombre):
        self.nombre = nombre
        self.proyectos = []

    def aceptar(self, proyecto):
        self.proyectos.append(proyecto)

f = Freelancer("Anadelys")
f.aceptar("Diseño Web")
print(f.nombre, "trabaja en:", f.proyectos)
