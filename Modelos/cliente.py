"""Creacion de la clase cliente para representar 
un cliente en el sistema."""
class cliente:
    def __init__(self, nombre, apellido, correo, telefono):
        """Los datos recibidos se almacenan como atributos de
        instancia para que cada objeto tenga su propia
        información."""

        #Contiene los datos del cliente
        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo
        self.telefono = telefono

    def mostrar_informacion(self):   
        """Devuelve los datos del cliente.""" 
        return (
            f"Nombre: {self.nombre}\n"
            f"Apellido: {self.apellido}\n"
            f"Correo: {self.correo}\n"
            f"Teléfono: {self.telefono}"
        )

    def __str__(self):
        """Permite mostrar el objeto cuando se imprima con
        la función print()."""
        return self.mostrar_informacion()
        