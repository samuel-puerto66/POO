#samuel puerto 3203084
class ElementoSistema:
    def __init__(self, nombre):
        self.nombre = nombre

class Archivo(ElementoSistema):
    def abrir(self):
        print(f"Abriendo archivo: {self.nombre}")

class Carpeta(ElementoSistema):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.elementos = []
    
    def agregar(self, elemento):
        self.elementos.append(elemento)
    
    def mostrar(self):
        print(f"Carpeta: {self.nombre}")
        for e in self.elementos:
            print(" -", e.nombre)

a1 = Archivo("documento.txt")
a2 = Archivo("foto.jpg")
carp = Carpeta("Mis Archivos")
carp.agregar(a1)
carp.agregar(a2)
carp.mostrar()
