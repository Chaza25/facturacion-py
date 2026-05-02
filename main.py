import factura

datos = []

productos = []

def agregarDatos():
    nombreCompleto = input("Ingrese el nombre completo de el cliente: ")
    cuit = int(input("Ingrese el cuit de el cliente: "))
    fechaCompra = input("Ingrese la fecha de la compra (dd/mm/yyyy): ")
    dato = factura.Encabezado(nombreCompleto, cuit, fechaCompra)
    datos.append(dato)
    print(f"\nEncabezado de {nombreCompleto} agregado con exito!")

def agregarProductos():
    nombreCompleto = input("\nIngrese el nombre completo de el cliente para agregar productos: ")
    clienteEncontrado = None
    for dato in datos:
        if dato.getNombre() == nombreCompleto:
            clienteEncontrado = dato
            break

    if clienteEncontrado:
        total = 0
        descripcion = input("Descripcion: ")
        cantidad = int(input("Ingrese la cantidad de producto: "))
        precio = float(input("Ingrese el precio unitario del producto: "))
        if cantidad >= 1:
            cantidadCargada = cantidad * precio
        else:
            print(f"lleva 0 productos de {descripcion}")
            cantidadCargada = 0
        #total =+ totalLinea
        producto = factura.Productos(clienteEncontrado.getNombre(), clienteEncontrado.getCuit(), clienteEncontrado.getFecha(), cantidad, descripcion, precio, cantidadCargada, total)
        productos.append(producto)
        #print(f"El total de la factura es de {total}")
    else:
        print(f"Cliente {nombreCompleto} no encontrado")

def imprimirFactura():
    if productos:
        print("Nombre: ", productos[0].getNombre())
        print("CUIT: ", productos[0].getCuit())
        print("Fecha: ", productos[0].getFecha())
        total = 0
        print("\nDetalle de los productos")
        for producto in productos:
            print("Descripcion: ", producto.getDescripcion())
            print("Cantidad: ", producto.getCantidad())
            print("Precio unitario: ", producto.getPrecio())
            print("Total de la linea de producto: ", producto.getCantidadCarga())
            total =+ producto.getCantidadCarga()
        print(f"el total de la factura es: {total}")
    else:
        print("No hay productos para imprimir")

def menu():
    opcion = 0
    while opcion != 4:
        print("\n1) Ingresar encabezado")
        print("2) Ingresar producto")
        print("3) Imprimir factura")
        print("4) Salir")
        opcion = int(input("\nIngrese la opcion deseada: "))
        if opcion == 1:
            agregarDatos()
        elif opcion == 2:
            agregarProductos()
        elif opcion == 3:
            imprimirFactura()
        elif opcion == 4:
            print("Saliendo del programa...")
        else:
            print("Ingreso una opcion incorrecta, vuelva a ingresar una opcion del 1 al 4")

menu()