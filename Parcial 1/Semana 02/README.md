# Taller práctico: clase Motocicleta

Este ejercicio de la asignatura Programación Orientada a Objetos muestra cómo representar motocicletas mediante una clase de Python.

## Contenido del programa

El archivo `Motocicleta.py` define la clase `Motocicleta`, cuyo constructor `__init__()` recibe la marca, el modelo y la velocidad inicial. La velocidad tiene un valor predeterminado de `0` si no se proporciona.

La clase incluye dos métodos:

- `acelerar()`: aumenta la velocidad en 80 km/h e informa la velocidad actual.
- `frenar()`: si la velocidad es de al menos 80 km/h, la reduce en 40 km/h; de lo contrario, la establece en 0.

Al final del archivo se crean dos objetos: una Yamaha FZ 250 y una Pulsar NS 200. El programa muestra sus datos iniciales y ejecuta los métodos de aceleración y frenado para cada una. Así se observa que cada objeto conserva sus propios atributos y cambia su velocidad de forma independiente.

## Ejecución

Desde la carpeta `Semana 02`, ejecuta:

```bash
python Motocicleta.py
```
