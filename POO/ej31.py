#samuel puerto 3203084
class Vehiculo:
    def __init__(self, nombre):
        self.nombre = nombre

class Ruta:
    def __init__(self, destino, hora):
        self.destino = destino
        self.hora = hora

v = Vehiculo("Buseta")
r = Ruta("Parque mosquera", "6:00 AM")

print(v.nombre, "va hacia", r.destino, "a las", r.hora)
