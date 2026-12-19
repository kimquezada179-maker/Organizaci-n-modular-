# Sistema básico de gestión de restaurante

Aplicación de consola desarrollada en Python para practicar la programación orientada a objetos. El programa registra clientes y productos dentro de una instancia de `Restaurante` y muestra la información almacenada en la terminal.

## Funcionalidades

- Crear clientes con nombre, apellido, correo electrónico y teléfono.
- Crear productos con nombre, precio y descripción.
- Agregar clientes y productos al restaurante.
- Mostrar por consola la lista de clientes y productos registrados.

## Estructura del proyecto

```text
RESTAURANTE_app/
├── main.py
├── Modelos/
│   ├── cliente.py
│   └── Producto.py
└── Servivios/
    └── restaurante.py
```

- `main.py`: punto de entrada del programa y creación de los datos de ejemplo.
- `Modelos/cliente.py`: define la clase `cliente`.
- `Modelos/Producto.py`: define la clase `Producto`.
- `Servivios/restaurante.py`: define la clase `Restaurante`, que administra los registros.


## Ejecución

Desde la carpeta raíz del proyecto, ejecuta:

```powershell
python main.py
```

El programa mostrará dos clientes y dos productos registrados:

```text
===Clientes registrados:===

Nombre: Juan
Apellido: Pérez
Correo: @juanperez786
Teléfono: 123456789

Nombre: María
Apellido: Gómez
Correo: @mariaGomez987
Teléfono: 987654321

===Productos registrados:===

Nombre: Pizza
Precio: 15.99
Descripción: Deliciosa pizza con ingredientes frescos

Nombre: Hamburguesa
Precio: 12.99
Descripción: Sabrosa hamburguesa con lechuga y tomate
```

## Clases principales

### `cliente`

Representa a un cliente y contiene:

- `nombre`
- `apellido`
- `correo`
- `telefono`

También proporciona `mostrar_informacion()` y una representación legible mediante `__str__`.

### `Producto`

Representa un producto del restaurante y contiene:

- `nombre`
- `precio`
- `descripcion`

### `Restaurante`

Administra colecciones de clientes y productos mediante los siguientes métodos:

- `agregar_cliente(cliente)`
- `agregar_producto(producto)`
- `mostrar_clientes()`
- `mostrar_productos()`

## Importancia de modularizar el software y separar responsabilidades

La modularización consiste en dividir un programa en archivos y componentes con funciones específicas. En este proyecto, las clases se encuentran separadas en módulos según su responsabilidad:

- `cliente.py` define la información y el comportamiento de los clientes.
- `Producto.py` define la información y el comportamiento de los productos.
- `restaurante.py` administra las colecciones de clientes y productos.
- `main.py` coordina la ejecución del programa y crea las instancias de ejemplo.

Separar responsabilidades facilita la comprensión, el mantenimiento y la reutilización del código. Cada componente puede modificarse o probarse sin afectar directamente a los demás. Además, esta organización permite que el proyecto crezca de manera ordenada.

## Autor
>Kimberly Gissel Quezada Armijos
