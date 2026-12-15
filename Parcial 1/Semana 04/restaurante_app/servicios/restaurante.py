from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Administra los productos y clientes registrados."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def registrar_producto(self, producto: Producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("\nProductos disponibles:")
        if not self.productos:
            print("No hay productos registrados.")
            return

        for producto in self.productos:
            print(f"- {producto}")

    def mostrar_clientes(self):
        print("\nClientes registrados:")
        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for cliente in self.clientes:
            print(f"- {cliente}")
