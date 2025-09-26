#samuel puerto 3203084
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.playlist = []

    def agregar(self, contenido):
        self.playlist.append(contenido)

u = Usuario("HAROL")
u.agregar("Película: Los 4 fantásticos ")
print("Playlist de", u.nombre, ":", u.playlist)
