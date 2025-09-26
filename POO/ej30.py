#samuel puerto 3203084
class Personaje:
    def __init__(self, nombre, vida):
        self.nombre = nombre
        self.vida = vida

    def atacar(self, enemigo):
        enemigo.vida -= 10
        print(self.nombre, "atacó a", enemigo.nombre)

p1 = Personaje("Héroe", 100)
p2 = Personaje("Monstruo", 80)

p1.atacar(p2)
print("Vida de", p2.nombre, ":", p2.vida)
