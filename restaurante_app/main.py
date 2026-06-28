from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

rest = Restaurante("Mi Restaurante")

p1 = Producto("Hamburguesa", 3.5, 10, True)
p2 = Producto("Pizza", 5.0, 8, True)

c1 = Cliente("Ana", 20, "0999999999", True)
c2 = Cliente("Luis", 25, "0988888888", True)

rest.agregar_producto(p1)
rest.agregar_producto(p2)

rest.agregar_cliente(c1)
rest.agregar_cliente(c2)

rest.mostrar_productos()
rest.mostrar_clientes()