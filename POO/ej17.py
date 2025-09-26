#samuel puerto 3203084
class Empleado:
    def __init__(self, nombre, salario_base):
        self.nombre = nombre
        self.salario_base = salario_base
    
    def calcular_salario(self):
        return self.salario_base

class EmpleadoCompleto(Empleado):
    def calcular_salario(self):
        return self.salario_base * 1.2 

class MedioTiempo(Empleado):
    def calcular_salario(self):
        return self.salario_base * 0.5

e1 = EmpleadoCompleto("giovanny", 1000)
e2 = MedioTiempo("mahecha", 1000)

print(e1.nombre, "gana:", e1.calcular_salario())
print(e2.nombre, "gana:", e2.calcular_salario())
