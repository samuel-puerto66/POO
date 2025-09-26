#samuel puerto 3203084
class Rectangulo:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
    
    def area(self):
        return self.ancho * self.alto
    
    def perimetro(self):
        return 2 * (self.ancho + self.alto)
    
    def cuadrado(self):
        return self.ancho == self.alto

r = Rectangulo(4, 4)
print("Área", r.area())
print("Es un cuadrado?", r.cuadrado())
