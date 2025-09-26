#samuel puerto 3203084
class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = True
    
    def prestar(self):
        if self.disponible:
            self.disponible = False
            print("Libro prestado")
        else:
            print("No disponible")
    
    def devolver(self):
        self.disponible = True
        print("Libro devuelto")

l = Libro("Python supermegadificil de malaver", "Samuel Pérez", "1234567890")
l.prestar()
l.devolver()
