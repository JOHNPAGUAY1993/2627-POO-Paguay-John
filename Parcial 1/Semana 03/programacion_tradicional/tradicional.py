# Registro de una mascota usando variables y funciones, sin clases.

nombre = ""
especie = ""
edad = 0


def registrar_mascota():
    global nombre, especie, edad

    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota en años: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese una edad válida usando números enteros.")


def mostrar_informacion():
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} años")


if __name__ == "__main__":
    registrar_mascota()
    mostrar_informacion()
