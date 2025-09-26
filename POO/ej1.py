#samuel puerto 3203084
class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
    
    def presentarse(self):
        print(f"Hola me llamo {self.nombre}, un {self.especie} de {self.edad} años.")


m1 = Mascota("hilary", "perro", 6)
m2 = Mascota("estela", "gato", 4)
m3 = Mascota("Rocky", "loro", 2)

m1.presentarse()
m2.presentarse()
m3.presentarse()
