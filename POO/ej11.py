#samuel puerto 3203084
class Reloj:
    def __init__(self, horas=0, minutos=0, segundos=0):
        self.horas = horas
        self.minutos = minutos
        self.segundos = segundos
    
    def avanzar(self):
        self.segundos += 1
        if self.segundos == 60:
            self.segundos = 0
            self.minutos += 1
        if self.minutos == 60:
            self.minutos = 0
            self.horas += 1
        if self.horas == 24:
            self.horas = 0
    
    def mostrar(self):
        print(f"{self.horas:02d}:{self.minutos:02d}:{self.segundos:02d}")

r = Reloj(23, 59, 58)
r.mostrar()
r.avanzar()
r.mostrar()
