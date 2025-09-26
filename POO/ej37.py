#samuel puerto 3203084
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.mensajes = []

    def enviar_mensaje(self, destino, texto):
        destino.mensajes.append((self.nombre, texto))

u1 = Usuario("sam")
u2 = Usuario("angie")

u1.enviar_mensaje(u2, "Hola sam cómo estás?")
u2.enviar_mensaje(u1, "Todo bien  angie. Y tú?")

print("📩 Mensajes de", u1.nombre, ":", u1.mensajes)
print("📩 Mensajes de", u2.nombre, ":", u2.mensajes)
