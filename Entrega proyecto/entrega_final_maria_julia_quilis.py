import sqlite3
from colorama import init, Fore, Back, Style
init(autoreset=True)

#===================================================================
# CONSTANTES
#===================================================================
NOMBRE_BASE_DATOS = "inventario.db"

#===================================================================
# FUNCIONES DE BASE DE DATOS
#===================================================================
def inicializar_base_datos():
    """
    Crea la tabla de productos para la base de datos, si ésta no existe.
    """
    conexion = None
    try:
        #Establecemos la conexión
        conexion = sqlite3.connect(NOMBRE_BASE_DATOS)
        #Creamos el cursor
        cursor = conexion.cursor()
        #Creamos la consulta SQL
        query = """
            CREATE TABLE IF NOT EXISTS productos(
                id_producto INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre_producto TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT NOT NULL
            )
        """
        #Ejecutamos la consulta
        cursor.execute(query)
        #Confirmamos la acción
        conexion.commit()
        print("¡Base de datos inicializada!")
    except sqlite3.Error as error:
        if conexion:
            conexion.rollback()
        print(f"Error al inicializar la base de datos: {error}")
    finally:
        if conexion:
            conexion.close()
        
    
def insertar_producto_base_datos(nombre_producto, descripcion, cantidad, precio, categoria):
    """
    Inserta un producto en la base de datos
    """
    conexion = None
    try:
        conexion = sqlite3.connect(NOMBRE_BASE_DATOS)
        cursor = conexion.cursor()
        query = """
            INSERT INTO productos (nombre_producto, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """
        parametros = (nombre_producto, descripcion, cantidad, precio, categoria)
        cursor.execute(query, parametros)
        conexion.commit()
        return True
    except sqlite3.Error as error:
        if conexion:
            conexion.rollback()
        print(f"Error al insertar un producto en la base de datos: {error}")
        return False
    finally:
        if conexion:
            conexion.close()
    
def obtener_productos_base_datos():
    conexion = sqlite3.connect(NOMBRE_BASE_DATOS)
    cursor = conexion.cursor()
    query = """
        SELECT id_producto, nombre_producto, descripcion, cantidad, precio, categoria FROM productos  
    """
    cursor.execute(query)
    productos = cursor.fetchall()
    conexion.close()
    return productos   

def obtener_producto_por_id_base_datos(id_producto):
    conexion = sqlite3.connect(NOMBRE_BASE_DATOS)
    cursor = conexion.cursor()
    query = """
          SELECT id_producto, nombre_producto, descripcion, cantidad, precio, categoria
          FROM productos
          WHERE id_producto = ?
    """
    parametros = (id_producto,)
    cursor.execute(query, parametros)
    producto = cursor.fetchone()
    conexion.close()
    return producto


def borrar_producto_base_datos(id_producto):
    """
    Función que elimina un registro de la tabla productos por medio del id.
    Args:
        id_producto (int): la clave primaria a eliminar
    Returns:
        bool: True o False si el producto con ese id_producto fue eliminada.
    """
    try:
        conexion = sqlite3.connect(NOMBRE_BASE_DATOS)
        cursor = conexion.cursor()
        query = """
                    DELETE FROM productos
                    WHERE id_producto = ?    
        """
        parametros = (id_producto,)
        cursor.execute(query, parametros)
        conexion.commit()
        
        filas_afectadas = cursor.rowcount
        registro_eliminado = filas_afectadas > 0
        return registro_eliminado
    
    except sqlite3.Error as error:
        conexion.rollback()
        print(f"Error al eliminar un producto: {error}")
        return False
    
    finally:
        conexion.close()
        
        
def actualizar_producto_base_datos(id_producto, nombre_producto, descripcion, cantidad, precio, categoria):
    try:
        conexion = sqlite3.connect(NOMBRE_BASE_DATOS)
        cursor = conexion.cursor()
        query = """
              UPDATE productos
              SET nombre_producto = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
              WHERE id_producto = ?  
        """
        parametros = (nombre_producto, descripcion, cantidad, precio, categoria, id_producto)
        cursor.execute(query, parametros)
        conexion.commit()
        filas_afectadas = cursor.rowcount
        return filas_afectadas > 0
    except sqlite3.Error as error:
        conexion.rollback()
        print(f"Error al actualizar un producto: {error}")
        return False 
    finally:
        conexion.close()
        
def obtener_productos_por_cantidad(cantidad):
    conexion = sqlite3.connect(NOMBRE_BASE_DATOS)
    cursor = conexion.cursor()
    query = """
          SELECT id_producto, nombre_producto, descripcion, cantidad, precio, categoria
          FROM productos
          WHERE cantidad <= ?  
    """
    parametros = (cantidad,)
    cursor.execute(query, parametros)
    productos = cursor.fetchall()
    conexion.close()
    return productos

#===================================================================
# FUNCIONES UTILITARIAS
#===================================================================
def mostrar_mensaje_exito(mensaje):
    print(f"{Fore.GREEN}{Style.BRIGHT}{mensaje}")
    
def mostrar_mensaje_error(mensaje):
    print(f"{Back.RED}{mensaje}")
    
def mostrar_mensaje_alerta(mensaje):
    print(f"{Fore.YELLOW}{mensaje}")
    
def validar_cadena(nombre_campo):
    """
    Valida que una cadena no esté vacía.
    Args:
        nombre_campo (str): el nombre del campo que se le solicita al usuario.
    Returns:
        str: una cadena no vacía
    """
    while True: #está constantemente corriendo
        input_campo = input(f"Ingrese el/la {nombre_campo}: ").strip().title()
        if not input_campo:
            mostrar_mensaje_error(f"El campo {nombre_campo} no puede ser vacío. Intente nuevamente")
        else:
            return input_campo

def validar_numero(nombre_campo):
    """
    Valida que el usuario ingrese un número positivo.
    Args:
        nombre_campo (str): el nombre del campo que se le solicita al usuario.
    Returns:
        int: un número entero positivo.
    """    
    while True:
        numero_ingresado = input(f"Ingrese {nombre_campo}: ")
        if numero_ingresado.isdigit() and int(numero_ingresado) > 0:
            return int(numero_ingresado)
        else:
            mostrar_mensaje_error(f"El campo {nombre_campo} debe ser numérico. Ingrese de nuevo.")

#===================================================================
# FUNCIONES PRINCIPALES
#===================================================================
def seleccionar_opcion():
    menu = """
        *** SISTEMA DE GESTIÓN BÁSICA DE PRODUCTOS ***
        1) Agregar producto
        2) Mostrar productos
        3) Buscar producto
        4) Eliminar producto
        5) Actualizar producto
        6) Reporte de productos con una cantidad menor o igual a un límite
        7) Salir
    """
    print(menu)
    opcion = input("Seleccione una opción (1-7): ")
    return opcion

def agregar_producto():
    #Validación del nombre del producto.
    nombre_producto = validar_cadena("Nombre del producto")
    #Validación de la descripción del producto
    descripcion = validar_cadena("Descripción del producto")
    #Validación de la cantidad disponible del producto
    cantidad = validar_numero("Cantidad del producto")
    #Validación del precio del producto
    precio = validar_numero("Precio del producto")
    #Validación de la categoría del producto.
    categoria = validar_cadena("Categoría del producto")
    
    #Llamamos a la función que inserta un producto en la base de datos
    resultado = insertar_producto_base_datos(nombre_producto, descripcion, cantidad, precio, categoria)
    if resultado:
        mostrar_mensaje_exito(f"¡Producto {nombre_producto} agregado exitosamente!")
    else:
        mostrar_mensaje_error("El producto no se pudo insertar")
    
def mostrar_productos():
    productos = obtener_productos_base_datos()
    if len(productos) == 0: 
        mostrar_mensaje_alerta("No hay productos disponibles para mostrar.")
    else:
        for producto in productos:
            print(f"ID: {producto[0]} - Nombre: {producto[1]} - Descripción: {producto[2]} - Cantidad: {producto[3]} - Precio: {producto[4]} - Categoría: {producto[5]}")

def buscar_producto():
    productos = obtener_productos_base_datos()
    if len(productos) == 0: 
        mostrar_mensaje_alerta("No hay productos para buscar.")
    else:
        for producto in productos:
            print(f"ID: {producto[0]} - Nombre: {producto[1]} - Descripción: {producto[2]} - Cantidad: {producto[3]} - Precio: {producto[4]} - Categoría: {producto[5]}")
        id_a_buscar = validar_numero("Ingrese el ID del producto a buscar")
        producto_buscado = obtener_producto_por_id_base_datos(id_a_buscar)
        if not producto_buscado:
            mostrar_mensaje_error(f"El producto con ID {id_a_buscar} no se encuentra en la lista de productos")
            return
        else:
            mostrar_mensaje_exito(f"El producto con ID {id_a_buscar} se encuentra en la lista de productos")

def eliminar_producto():
    productos = obtener_productos_base_datos()
    if len(productos) == 0:
        mostrar_mensaje_alerta("No hay productos para eliminar")
    else:
        for producto in productos:
            print(f"ID: {producto[0]} - Nombre: {producto[1]} - Descripción: {producto[2]} - Cantidad: {producto[3]} - Precio: {producto[4]} - Categoría: {producto[5]}")
        id_a_eliminar = validar_numero("Ingrese el ID del producto a eliminar")
        producto = obtener_producto_por_id_base_datos(id_a_eliminar)
        if not producto:
            mostrar_mensaje_alerta(f"No existe el producto con el siguiente ID: {id_a_eliminar}")
        else:
            confirmacion = input("¿Desea eliminar el producto (S/N)?: ").strip().lower()
            if confirmacion == 's':
                producto_eliminado = borrar_producto_base_datos(id_a_eliminar)
                if producto_eliminado:
                    mostrar_mensaje_exito(f"El producto con ID {id_a_eliminar} ha sido eliminado de la lista de productos.")
                else:
                    mostrar_mensaje_error("No se pudo eliminar el producto")
            else:
                mostrar_mensaje_alerta("Operación cancelada")
    
def actualizar_producto():
    productos = obtener_productos_base_datos()
    if len(productos) == 0:
        mostrar_mensaje_alerta("No hay productos para actualizar")
        return
    for producto in productos:
        print(f"ID: {producto[0]} - Nombre: {producto[1]} - Descripción: {producto[2]} - Cantidad: {producto[3]}- Precio: {producto[4]} - Categoría: {producto[5]}")
    id_producto = validar_numero("ID del producto a actualizar")
    producto = obtener_producto_por_id_base_datos(id_producto)
    if not producto:
        mostrar_mensaje_alerta(f"No existe el producto con ID {id_producto}")
        return
    print("Ingrese los nuevos datos del producto: ")
    nombre_producto = validar_cadena("Nombre")
    descripcion = validar_cadena("Descripción")
    cantidad = validar_numero("Cantidad")
    precio = validar_numero("Precio")
    categoria = validar_cadena("Categoría")
    
    producto_actualizado = actualizar_producto_base_datos(id_producto, nombre_producto, descripcion, cantidad, precio, categoria)
    if producto_actualizado:
        mostrar_mensaje_exito(f"El producto con ID {id_producto} ha sido actualizado.")
    else:
        mostrar_mensaje_error("El producto no ha sido actualizado")       

def reporte_de_productos():
    limite = validar_numero("cantidad")
    productos = obtener_productos_por_cantidad(limite)
    if len(productos) == 0:
        mostrar_mensaje_alerta(f"No hay productos con cantidad <= {limite}")
        return
    print(f"Productos con cantidad menor o igual a {limite}")
    for producto in productos:
        print(f"ID: {producto[0]} - Nombre: {producto[1]} - Descripción: {producto[2]} - Cantidad: {producto[3]} - Precio: {producto[4]} - Categoría: {producto[5]}")
    
    
#=================================================================
# MENÚ
#=================================================================
def main():
    inicializar_base_datos()
    print("¡Bienvenidos al sistema de gestión básica de productos!")
    while True:
        opcion_elegida = seleccionar_opcion()
        match opcion_elegida:
            case '1': 
                agregar_producto()            
            case '2':
                mostrar_productos()
            case '3':
                buscar_producto()
            case '4':
                eliminar_producto()
            case '5':
                actualizar_producto()
            case '6':
                reporte_de_productos()
            case '7':
                print("Muchas gracias por utilizar el sistema. ¡Hasta la próxima!")
                break
            case _: 
                print("Opción inválida. Seleccione nuevamente.")
    
if __name__ == '__main__':
    main()