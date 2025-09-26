#samuel puerto 3203084
class Instrumento:
    def tocar(self):
        pass

class Guitarra(Instrumento):
    def tocar(self):
        print("tocando 🎸")

class Piano(Instrumento):
    def tocar(self):
        print("tocando 🎹")

class Bateria(Instrumento):
    def tocar(self):
        print("tocando 🥁")

g = Guitarra()
p = Piano()
b = Bateria()

g.tocar()
p.tocar()
b.tocar()
