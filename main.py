from Modelos.cliente import cliente
from Modelos.Producto import Producto
from Servicios.restaurante import Restaurante

"""Este es el archivo principal del programa. Aquí se crean 
instancias de las clases cliente, Producto y Restaurante, y se
agregan clientes y productos al restaurante. Finalmente, se
muestran los clientes y productos registrados en el restaurante."""


if __name__ == "__main__": #verifica si el archivo se está ejecutando directamente y no importado como módulo
    # Crear instancias de las clases
    cliente1 = cliente("Juan", "Pérez", "@juanperez786", "123456789")
    cliente2 = cliente("María", "Gómez", "@mariaGomez987", "987654321")
    producto1 = Producto("Pizza", 15.99, "Deliciosa pizza con ingredientes frescos")
    producto2 = Producto("Hamburguesa", 12.99, "Sabrosa hamburguesa con lechuga y tomate")

    #esta línea crea una instancia de la clase Restaurante, que representa un restaurante en el sistema. La instancia se almacena en la variable restaurante.
    restaurante = Restaurante()

    # Agregar clientes y productos al restaurante
    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)

    # Mostrar clientes y productos registrados
    print("===Clientes registrados:===\n")
    restaurante.mostrar_clientes()
    print("===Productos registrados:===\n")
    restaurante.mostrar_productos()
