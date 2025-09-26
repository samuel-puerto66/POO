#samuel puerto 3203084
class Contacto:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

class Agenda:
    def __init__(self):
        self.contactos = []
    
    def agregar(self, contacto):
        self.contactos.append(contacto)
    
    def buscar(self, nombre):
        for c in self.contactos:
            if c.nombre == nombre:
                return f"{c.nombre}: {c.telefono}"
        return "Contacto no encontrado"

agenda = Agenda()
agenda.agregar(Contacto("david", "313299382"))
agenda.agregar(Contacto("nicolas", "3115568560"))

print(agenda.buscar("david"))
print(agenda.buscar("nicolas"))
