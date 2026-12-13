# Taller práctico - Semana 2
##Asignatura:Programación Orientada a Objetos (F)
##Estudiante: Paguay Hidalgo John Henry
##Docente:Ing. Edwin Gustavo Fernández Sánchez, Mg.

class Motocicleta:
    
    def __init__(self, marca, modelo, velocidad=0):     
        self.marca = marca
        self.modelo = modelo
        self.velocidad = velocidad

    def acelerar(self):
        self.velocidad += 80
        print(f"{self.marca} {self.modelo} está acelerando.")
        print(f"Velocidad actual: {self.velocidad} km/h")

    def frenar(self):
        if self.velocidad >= 40:
            self.velocidad -= 40
        else:
            self.velocidad = 0

        print(f"{self.marca} {self.modelo} está frenando.")
        print(f"Velocidad actual: {self.velocidad} km/h")


motocicleta1 = Motocicleta("Yamaha", "fz 250", 10)
motocicleta2 = Motocicleta("Pulsar", "NS 200", 15)

print("\n== MOTOCICLETA 1 ==")
print(f"Marca: {motocicleta1.marca}")
print(f"Modelo: {motocicleta1.modelo}")
print(f"Velocidad inicial: {motocicleta1.velocidad} km/h")
motocicleta1.acelerar()
motocicleta1.frenar()


print("\n== MOTOCICLETA 2 ==")
print(f"Marca: {motocicleta2.marca}")
print(f"Modelo: {motocicleta2.modelo}")
print(f"Velocidad inicial: {motocicleta2.velocidad} km/h")
motocicleta2.acelerar()
motocicleta2.frenar()
