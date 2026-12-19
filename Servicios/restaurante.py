class Restaurante:
    def __init__(self):
        """Inicializa las listas vacías de clientes y productos."""

        #Contiene los datos del restaurante
        self.clientes = []
        self.productos = []

    def agregar_cliente(self, cliente):
        """Agrega un cliente a la lista de clientes del restaurante."""
        self.clientes.append(cliente)

    def agregar_producto(self, producto):
        """Agrega un producto a la lista de productos del restaurante."""
        self.productos.append(producto)

    def mostrar_productos(self):
        """Imprime en consola los productos registrados."""
        for producto in self.productos:
            print(producto)
            print("\n")
    def mostrar_clientes(self):
        """Imprime en consola los clientes registrados."""
        for cliente in self.clientes:
            print(cliente)
            print("\n")
