#samuel puerto 3203084
class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre

class Profesor:
    def __init__(self, nombre):
        self.nombre = nombre

class Clase:
    def __init__(self, materia, profesor):
        self.materia = materia
        self.profesor = profesor

e = Estudiante("Angie")
p = Profesor("Juan")
c = Clase("Guitarra", p.nombre)

print(e.nombre, "tiene clase de", c.materia, "con", c.profesor)
