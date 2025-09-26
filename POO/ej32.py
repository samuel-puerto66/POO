#samuel puerto 3203084
class Paciente:
    def __init__(self, nombre):
        self.nombre = nombre

class Doctor:
    def __init__(self, nombre):
        self.nombre = nombre

class Cita:
    def __init__(self, paciente, doctor, fecha):
        self.paciente = paciente
        self.doctor = doctor
        self.fecha = fecha

p = Paciente("kevin")
d = Doctor("Doctor López")
c = Cita(p.nombre, d.nombre, "10/10/2025")

print("Cita:", c.paciente, "con", c.doctor, "el", c.fecha)
