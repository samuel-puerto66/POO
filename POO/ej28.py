#samuel puerto 3203084
class Libro:
    def __init__(self, titulo):
        self.titulo = titulo
        self.prestado = False

    def prestar(self):
        self.prestado = True

l1 = Libro("Python de malaver super largo")
l1.prestar()
print(l1.titulo, "prestado:", l1.prestado)
