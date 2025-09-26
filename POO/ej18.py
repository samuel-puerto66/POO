#samuel puerto 3203084
import math

class Forma:
    def area(self):
        pass

    def perimetro(self):
        pass

class Triangulo(Forma):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    
    def area(self):
        return (self.base * self.altura) / 2
    
    def perimetro(self):
        return self.base * 3  

class Cuadrado(Forma):
    def __init__(self, lado):
        self.lado = lado
    
    def area(self):
        return self.lado ** 2
    
    def perimetro(self):
        return self.lado * 4

t = Triangulo(4, 3)
c = Cuadrado(5)

print("Área triángulo:", t.area())
print("Perímetro triángulo:", t.perimetro())
print("Área cuadrado:", c.area())
print("Perímetro cuadrado:", c.perimetro())
