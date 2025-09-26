#samuel puerto 3203084
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.likes = 0

    def dar_like(self):
        self.likes += 1

u1 = Usuario("Carlos")
u1.dar_like()
u1.dar_like()
print(u1.nombre, "tiene", u1.likes, "likes")
