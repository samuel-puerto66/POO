#samuel puerto 3203084
class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
    
    def mostrar(self):
        print(f"{self.marca} {self.modelo}")

class Carro(Vehiculo):
    def conducir(self):
        print("piloteando un carro")

class Moto(Vehiculo):
    def conducir(self):
        print("piloteando una moto")

class Bicicleta(Vehiculo):
    def conducir(self):
        print("piloteando una bicicleta")

c = Carro("Mitsubishi", "outlander")
m = Moto("Yamaha", "R3")
b = Bicicleta("optimus", "azul")

c.mostrar(); c.conducir()
m.mostrar(); m.conducir()
b.mostrar(); b.conducir()
