from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


if __name__ == "__main__":
    # Se crean el restaurante y algunos objetos para demostrar el sistema.
    restaurante = Restaurante("Sabores Amazónicos")
    producto1 = Producto("Maito de pescado", "Plato principal", 8.50)
    producto2 = Producto("Jugo de guayusa", "Bebida", 2.00)
    cliente1 = Cliente("Ana López", "0991234567")
    cliente2 = Cliente("Carlos Pérez", "0987654321")

    # El servicio registra y muestra la información de los objetos.
    restaurante.registrar_producto(producto1)
    restaurante.registrar_producto(producto2)
    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    print(f"=== Restaurante {restaurante.nombre} ===")
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()
