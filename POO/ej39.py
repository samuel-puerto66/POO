#samuel puerto 3203084
class Tarea:
    def __init__(self, nombre):
        self.nombre = nombre
        self.completada = False

    def marcar_completada(self):
        self.completada = True

class Proyecto:
    def __init__(self, nombre):
        self.nombre = nombre
        self.tareas = []

    def agregar_tarea(self, tarea):
        self.tareas.append(tarea)

p = Proyecto("Página Web")
t1 = Tarea("Diseño")
t2 = Tarea("Programación")

p.agregar_tarea(t1)
p.agregar_tarea(t2)

t1.marcar_completada()

for t in p.tareas:
    print(t.nombre, "- Completada:", t.completada)
