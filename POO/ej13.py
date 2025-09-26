#samuel puerto 3203084
class Temperatura:
    def __init__(self, celsius=0):
        self.celsius = celsius
    
    def a_fahrenheit(self):
        return (self.celsius * 9/5) + 32
    
    def a_kelvin(self):
        return self.celsius + 273.15

t = Temperatura(25)
print("Fahrenheit:", t.a_fahrenheit())
print("Kelvin:", t.a_kelvin())
