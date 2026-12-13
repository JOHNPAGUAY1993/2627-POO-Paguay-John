# Semana 2: Taller Práctico — Mi primer modelo orientado a objetos en Python

## Información Académica

- **Universidad:** Universidad Estatal Amazónica (UEA)
- **Carrera:** Tecnologías de Información
- **Asignatura:** Programación Orientada a Objetos — Paralelo (F)
- **Estudiante:** John Paguay (`Paguay Hidalgo John Henry`)
- **Docente:** Ing. Edwin Gustavo Fernández Sánchez, Mg.
- **Tema:** Técnicas de programación (Clases y Objetos en Python)
- **Apertura:** lunes, 30 de noviembre de 2026, 07:00
- **Cierre:** domingo, 20 de diciembre de 2026, 23:59

## Contexto y objetivo de la tarea

La presente actividad corresponde a la **Semana 2** de la asignatura **Programación Orientada a Objetos**. Su propósito es aplicar los conceptos básicos de **clases** y **objetos** mediante el desarrollo de un programa sencillo en Python, relacionando los fundamentos de la Programación Orientada a Objetos con situaciones del mundo real, fortaleciendo la comprensión de la abstracción y la organización básica del software, además de realizar la primera experiencia de publicación de código mediante un repositorio en GitHub.

## Explicación del modelo orientado a objetos implementado

Para cumplir con la tarea, en el archivo [`Motocicleta.py`](Motocicleta.py) se aplicó la **abstracción** para representar una motocicleta del mundo real mediante la clase `Motocicleta`.

### 1. Definición de la clase y constructor (`__init__`)

La clase `Motocicleta` define el molde a partir del cual se crean los objetos. Su método constructor `__init__(self, marca, modelo, velocidad=0)` inicializa el estado propio de cada instancia mediante el parámetro `self`:

- `marca`: almacena la marca de la motocicleta (por ejemplo, `"Yamaha"` o `"Pulsar"`).
- `modelo`: almacena el modelo específico (por ejemplo, `"fz 250"` o `"NS 200"`).
- `velocidad`: almacena la velocidad actual en `km/h` (si no se especifica, inicia en `0` por defecto).

### 2. Comportamiento mediante métodos

La clase encapsula dos acciones principales que modifican y muestran el estado del objeto:

- **`acelerar(self)`**: incrementa `self.velocidad` en `80` km/h e imprime en pantalla que la motocicleta está acelerando junto con su velocidad actualizada.
- **`frenar(self)`**: verifica si `self.velocidad >= 40`; de ser así, reduce la velocidad en `40` km/h. Si la velocidad actual es menor a `40` km/h, la ajusta directamente a `0` km/h para evitar velocidades negativas, y muestra la velocidad resultante.

### 3. Creación y prueba de objetos (instancias)

En el programa principal se instancian dos objetos independientes de la clase `Motocicleta`, demostrando que cada objeto conserva sus propios atributos y responde de forma individual a los métodos:

1. **`motocicleta1`**: marca `Yamaha`, modelo `fz 250`, velocidad inicial `10` km/h. Al acelerar sube a `90` km/h y al frenar baja a `50` km/h.
2. **`motocicleta2`**: marca `Pulsar`, modelo `NS 200`, velocidad inicial `15` km/h. Al acelerar sube a `95` km/h y al frenar baja a `55` km/h.

## Ejecución y resultado esperado

Para ejecutar el programa dentro de esta carpeta:

```bash
python Motocicleta.py
```

O desde la raíz del repositorio:

```bash
python "Pracial 1/Semana 02/Motocicleta.py"
```

Salida en consola:

```text
== MOTOCICLETA 1 ==
Marca: Yamaha
Modelo: fz 250
Velocidad inicial: 10 km/h
Yamaha fz 250 está acelerando.
Velocidad actual: 90 km/h
Yamaha fz 250 está frenando.
Velocidad actual: 50 km/h

== MOTOCICLETA 2 ==
Marca: Pulsar
Modelo: NS 200
Velocidad inicial: 15 km/h
Pulsar NS 200 está acelerando.
Velocidad actual: 95 km/h
Pulsar NS 200 está frenando.
Velocidad actual: 55 km/h
```
