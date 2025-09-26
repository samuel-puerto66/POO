#samuel puerto 3203084
import random

class Carta:
    def __init__(self, valor, palo):
        self.valor = valor
        self.palo = palo

class Baraja:
    def __init__(self):
        self.cartas = []
        valores = ["A", "2", "3", "4", "5"]
        palos = ["Corazones", "Picas"]
        for v in valores:
            for p in palos:
                self.cartas.append(Carta(v, p))

    def repartir(self):
        return random.choice(self.cartas)

b = Baraja()
carta = b.repartir()
print("Te salió:", carta.valor, "de", carta.palo)
