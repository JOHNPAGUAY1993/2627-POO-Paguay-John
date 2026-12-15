# Clase Mascota: representa los datos y acciones que el sistema necesita.
class Mascota:
    # El constructor inicializa los atributos de cada mascota.
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Muestra de forma organizada la información de la mascota.
    def mostrar_informacion(self):
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} años")

    # Muestra un sonido de acuerdo con la especie.
    def hacer_sonido(self):
        especie = self.especie.strip().lower()
        if especie == "perro":
            print(f"{self.nombre} dice: ¡Guau!")
        elif especie == "gato":
            print(f"{self.nombre} dice: ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido.")
