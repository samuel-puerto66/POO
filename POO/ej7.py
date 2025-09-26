#samuel puerto 3203084
class ContadorTexto:
    def __init__(self, texto):
        self.texto = texto
    
    def contar_palabras(self):
        return len(self.texto.split())
    
    def contar_caracteres(self):
        return len(self.texto)
    
    def contar_lineas(self):
        return len(self.texto.split("\n"))

texto = """esto es una tarea larga de phyton"""
c = ContadorTexto(texto)
print("Palabras:", c.contar_palabras())
print("Caracteres:", c.contar_caracteres())
print("Líneas:", c.contar_lineas())
