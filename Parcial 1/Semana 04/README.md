# Sistema modular de gestión de restaurante

**Estudiante:** John Henry Paguay Hidalgo

**Asignatura:** Programación Orientada a Objetos

**Institución:** Universidad Estatal Amazónica (UEA), carreras en línea

## Descripción

Este proyecto demuestra la organización modular de un programa Python mediante un ejemplo sencillo de restaurante. Registra productos y clientes, y muestra la información en consola. `Producto` y `Cliente` representan los modelos; `Restaurante` administra sus registros. Las clases incluyen constructores y el método especial `__str__()` para presentar sus objetos como texto.

## Estructura

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
```

- `modelos/producto.py`: define los datos y la representación de un producto.
- `modelos/cliente.py`: define los datos y la representación de un cliente.
- `servicios/restaurante.py`: registra y muestra productos y clientes.
- `main.py`: crea los objetos, los registra y coordina la demostración.

## Ejecución

Desde la carpeta `Semana 04`, ejecuta:

```bash
python restaurante_app/main.py
```

## Reflexión

Modularizar permite que cada archivo tenga una responsabilidad clara: los modelos describen las entidades, el servicio administra la información y `main.py` inicia el programa. Esta separación facilita comprender, probar y ampliar el proyecto sin concentrar todo el código en un solo archivo.
