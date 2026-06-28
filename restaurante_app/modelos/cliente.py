class Cliente:
    def __init__(self, nombre, edad, telefono, activo):
        self.nombre = nombre
        self.edad = edad
        self.telefono = telefono
        self.activo = activo

    def __str__(self):
        return f"{self.nombre} - {self.edad} - {self.telefono} - {self.activo}"