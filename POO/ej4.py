#samuel puerto 3203084
class ListaTareas:
    def __init__(self):
        self.tareas = []
    
    def agregar(self, tarea):
        self.tareas.append({"tarea": tarea, "hecha": False})
    
    def eliminar(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas.pop(indice)
    
    def marcar_completada(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas[indice]["hecho"] = True
    
    def mostrar(self):
        for i, t in enumerate(self.tareas):
            estado = "✔" if t["hecho"] else "✘"
            print(f"{i}. {t['tarea']} [{estado}]")

lista = ListaTareas()
lista.agregar("Hacer ejercicio")
lista.agregar("Estudiar Python")
lista.marcar_completada(1)
lista.mostrar()
