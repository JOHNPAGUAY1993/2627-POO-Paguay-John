# Gestión de mascotas

**Estudiante:** John Henry Paguay Hidalgo

Este ejercicio registra y muestra el nombre, la especie y la edad de una mascota mediante dos enfoques de programación.

## Programación tradicional

La carpeta `programacion_tradicional` contiene `tradicional.py`. El programa usa variables y funciones, solicita los datos por teclado y muestra la información organizada. No utiliza clases.

Desde la carpeta `Semana 03`, ejecuta:

```bash
python programacion_tradicional/tradicional.py
```

## Programación orientada a objetos

La carpeta `programacion_poo` contiene `mascota.py`, que define la clase `Mascota`, y `main.py`, que crea dos objetos y llama a sus métodos `mostrar_informacion()` y `hacer_sonido()`.

Desde la carpeta `Semana 03`, ejecuta:

```bash
python programacion_poo/main.py
```

## Reflexión

La programación tradicional resuelve el ejercicio con variables y funciones separadas. Es directa para un caso sencillo, pero al agregar más mascotas habría que organizar y pasar más datos entre funciones. La programación orientada a objetos agrupa los atributos y comportamientos relacionados en la clase `Mascota`; así, cada objeto mantiene su propia información y puede usar los mismos métodos. Para este ejemplo ambos enfoques cumplen el objetivo, aunque la POO facilita ampliar el sistema con más mascotas y comportamientos.
