#samuel puerto 3203084
class Paciente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.historial = []

    def agregar_tratamiento(self, tratamiento):
        self.historial.append(tratamiento)

p = Paciente("Carlos")
p.agregar_tratamiento("Antibióticos")
print("Historial de", p.nombre, ":", p.historial)
