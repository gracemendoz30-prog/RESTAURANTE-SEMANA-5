class Producto:
    def __init__(self, nombre, precio, cantidad, disponible):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.disponible = disponible

    def __str__(self):
        return f"{self.nombre} - {self.precio} - {self.cantidad} - {self.disponible}"