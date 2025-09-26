#samuel puerto 3203084
class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.notas = []

    def agregar_nota(self, nota):
        self.notas.append(nota)

    def promedio(self):
        if len(self.notas) == 0:
            return 0
        return sum(self.notas) / len(self.notas)

e1 = Estudiante("michael")
e1.agregar_nota(4.0)
e1.agregar_nota(3.5)
e1.agregar_nota(5.0)

print("Promedio de", e1.nombre, "es", e1.promedio())
