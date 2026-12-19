"""Creacion de la clase Producto para representar 
un producto en el sistema."""
class Producto:

    def __init__(self, nombre, precio, descripcion):
        """Los datos recibidos se almacenan como atributos de
        instancia para que cada objeto tenga su propia
        información."""

        #Contiene los datos del producto
        self.nombre = nombre
        self.precio = precio
        self.descripcion = descripcion

    def mostrar_informacion(self):
        """Devuelve los datos del producto."""
        return (
            f"Nombre: {self.nombre}\n"
            f"Precio: {self.precio:.2f}\n"
            f"Descripción: {self.descripcion}"
        )

    def __str__(self):
        """Permite mostrar el objeto cuando se imprima con
        la función print()."""
        return self.mostrar_informacion()
        