"""
Estructura de los productos:

producto -> [nombre, categoría, precio]

Estructura de la lista de productos:

lista_de_productos -> [[nombre, categoria, precio]]
"""
#Inicializo con una lista vacía.
lista_de_productos = []

#Armo el menú de opciones:
menu = """
       *** SISTEMA DE GESTIÓN BÁSICA DE PRODUCTOS *** 
       1) Agregar producto
       2) Mostrar productos
       3) Buscar producto
       4) Eliminar producto
       5) Salir
       """
       
print("¡Bienvenidos al sistema de gestión básica de productos!")

while True:
    print(menu)
    opcion_elegida = input("Seleccione una opción (1-5): ").strip()
    match opcion_elegida:
        # ***Opción 1: se agrega un producto a la lista***
        case '1': 
            #Valido que el producto tenga un nombre, es decir, que no pueda estar vacío.
            while True:
                nombre = input("Ingrese el nombre del producto: ").strip().capitalize()
                if not nombre:
                    print("¡Error! El nombre del producto no puede estar vacío. Ingrese nuevamente.")
                else:
                    break
            
            #Valido que la categoría del producto no esté vacío.
            while True:
                categoria = input("Ingrese la categoría en la que pertenece el producto: ").strip().capitalize()
                if not categoria:
                    print("¡Error! El producto debe pertenecer a una categoría. Ingrese nuevamente.")
                else:
                    break
            
            #Valido que el precio del producto sea un precio válido. 
            #Para que sea un precio válido, debe ser un número positivo y no debe contener centavos.
            while True:
                precio = input("Ingrese el precio del producto: ").strip()
                if precio.isdigit() and int(precio) > 0:
                    precio = int(precio)
                    break
                else: #Acá entra si me pasan un precio negativo o con centavos
                    print("El precio del producto no es válido. Ingrese nuevamente.")
            
            #Creo el producto
            nuevo_producto = [nombre, categoria, precio]
            #Lo agrego a la lista de productos.
            lista_de_productos.append(nuevo_producto)
            #Le aviso al usuario que el producto ha sido agregado a la lista.
            print(f"El producto {nombre} ha sido agregado a la lista exitosamente.")
        
        # ***Opción 2: Se muestran los productos***      
        case '2':
            if len(lista_de_productos) == 0: #Como la lista es vacía, no tengo productos para mostrar.
                print("No hay productos disponibles para mostrar.")
            else: #Puedo mostrar los productos de la lista ya que no es vacía.
                for indice in range(len(lista_de_productos)):
                    #indice. Nombre del producto - Categoría del producto - Precio del producto
                    print(f"{indice}. Nombre: {lista_de_productos[indice][0]} - Categoría: {lista_de_productos[indice][1]} - Precio: {lista_de_productos[indice][2]}")
                                 
        # ***Opción 3: Buscamos un producto***
        case '3':
            if len(lista_de_productos) == 0: #Como la lista es vacía, no tengo productos para buscar.
                print("No hay productos para buscar.")
            else:
                nombre_a_buscar = input("Ingrese el nombre del producto que desea buscar: ").strip().lower()
                if not nombre_a_buscar: #El usuario no me puede pasar un nombre vacío 
                    print("El nombre a buscar no puede ser vacío. Ingrese nuevamente")
                else:
                    producto_encontrado = False
                    for producto in lista_de_productos: #Voy chequeando para cada producto de la lista.
                        if nombre_a_buscar in producto[0].lower(): #Chequeo si coinciden los nombres.
                            print(f"Producto encontrado: {producto[0]} - Categoría: {producto[1]} - Precio: {producto[2]}")
                            producto_encontrado = True
                    if not producto_encontrado:
                        print(f"El producto {nombre_a_buscar} no se encuentra en la lista de productos.")
              
        # ***Opción 4: Elimino un producto***  
        case '4':
            if len(lista_de_productos) == 0: #Como la lista es vacía, no tengo productos para eliminar.
                print("No hay productos para eliminar.")
            else:
                print("Listado de productos: ")
                for indice in range(len(lista_de_productos)): #Muestro todos los productos (con sus índices) que hay en la lista
                    print(f"{indice} - Producto: {lista_de_productos[indice][0]}")
                
                posicion_a_eliminar = input("Ingrese la posición del producto que desea eliminar: ").strip()
                if posicion_a_eliminar.isdigit(): #Verifico que la posición pasada sea un entero positivo
                    posicion_a_eliminar = int(posicion_a_eliminar)
                    if posicion_a_eliminar >= 0 and posicion_a_eliminar < len(lista_de_productos): #Verifico que la posición sea válida, es decir, esté entre [0, len(lista_de_productos)-1]
                        producto_a_eliminar = lista_de_productos.pop(posicion_a_eliminar) #Elimino el elemento de la lista y retorno el contenido que hay en esa posición
                        print(f"El producto {producto_a_eliminar[0]} ha sido eliminado de la lista de productos.")
                    else: #El usuario pasó una posición inválida
                        print("La posición que ingresó es inválida. Intente nuevamente.")
                else: #La posición pasada no es dígito. Acá también tengo en cuenta si paso un número negativo (por el -)
                    print("La posición debe ser un número. Intente nuevamente.")
        #***Opción 5: Salgo del sistema***    
        case '5':
            print("Muchas gracias por utilizar el sistema. ¡Hasta la próxima!")
            break
        case _: #El usuario entra acá si seleccionó una opción inválida.
            print("Opción inválida. Seleccione nuevamente.")
    