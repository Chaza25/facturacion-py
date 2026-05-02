class Encabezado:
    def __init__(self, nombreCompleto, cuit, fechaCompra):
        self.nombreCompleto = nombreCompleto
        self.cuit = cuit
        self.fechaCompra = fechaCompra
    def getNombre(self):
        return self.nombreCompleto
    def getCuit(self):
        return self.cuit
    def getFecha(self):
        return self.fechaCompra
    def setNombre(self, nombreCompleto):
        self.nombreCompleto = nombreCompleto
    def setCuit(self, cuit):
        self.cuit = cuit
    def setFecha(self, fechaCompra):
        self.fechaCompra = fechaCompra

class Productos(Encabezado):
    def __init__(self, nombreCompleto, cuit, fechaCompra, cantidad, descripcion, precio, cantidadCargada, total):
        super().__init__(nombreCompleto, cuit, fechaCompra)
        self.cantidad = cantidad
        self.descripcion = descripcion
        self.precio = precio
        self.cantidadCargada = cantidadCargada
        self.total = total
    def getCantidad(self):
        return self.cantidad
    def getDescripcion(self):
        return self.descripcion
    def getPrecio(self):
        return self.precio
    def getCantidadCarga(self):
        return self.cantidadCargada
    def getTotal(self):
        return self.total
    def setCantidad(self, cantidad):
        self.cantidad = cantidad
    def setDescripcion(self, descripcion):
        self.descripcion = descripcion
    def setPrecio(self, precio):
        self.precio = precio
    def setCantidadCarga(self, cantidadCargada):
        self.cantidadCargada = cantidadCargada
    def setTotal(self, total):
        self.total = total