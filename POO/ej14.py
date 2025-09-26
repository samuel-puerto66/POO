#samuel puerto 3203084
import random

class Dado:
    def __init__(self, caras=6):
        self.caras = caras
        self.lanzamientos = []
    
    def lanzar(self):
        resultado = random.randint(1, self.caras)
        self.lanzamientos.append(resultado)
        return resultado
    
    def estadisticas(self):
        return {n: self.lanzamientos.count(n) for n in range(1, self.caras+1)}

d = Dado(6)
print("Lanzado:", d.lanzar())
print("Estadísticas:", d.estadisticas())
