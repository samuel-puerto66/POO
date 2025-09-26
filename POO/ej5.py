#samuel puerto 3203084
class Estudiante:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.calificaciones = []
    
    def agregar_nota(self, nota):
        self.calificaciones.append(nota)
    
    def promedio(self):
        if len(self.calificaciones) == 0:
            return 0
        return sum(self.calificaciones) / len(self.calificaciones)

est = Estudiante("Samuel", 20)
est.agregar_nota(5)
est.agregar_nota(4)
est.agregar_nota(3)
print("Promedio:", est.promedio())
