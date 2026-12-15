from mascota import Mascota


if __name__ == "__main__":
    # Se crean dos objetos de la clase Mascota.
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    # Cada objeto muestra su información y realiza su sonido.
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
