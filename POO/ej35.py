#samuel puerto 3203084
class Candidato:
    def __init__(self, nombre):
        self.nombre = nombre
        self.votos = 0

    def votar(self):
        self.votos += 1

c1 = Candidato("Jona")
c2 = Candidato("Fernando")

c1.votar()
c1.votar()
c2.votar()

print(c1.nombre, "tiene", c1.votos, "votos")
print(c2.nombre, "tiene", c2.votos, "votos")
