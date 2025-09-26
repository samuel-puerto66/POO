#samuel puerto 3203084
import time

class Semaforo:
    def __init__(self):
        self.estados = ["Rojo", "Verde", "Amarillo"]
        self.actual = 0
    
    def cambiar(self):
        self.actual = (self.actual + 1) % len(self.estados)
    
    def mostrar(self):
        print("Semáforo:", self.estados[self.actual])

s = Semaforo()
for _ in range(5):
    s.mostrar()
    time.sleep(1)  
    s.cambiar()
