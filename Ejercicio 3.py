from abc import ABC, abstractmethod
import random

class Cliente:
    def __init__(self, nombre, ciudad, pais):
        self.nombre = nombre
        self.ciudad = ciudad
        self.pais = pais

class pedido(ABC):
    def __init__(self, cliente):
        self.cliente = cliente
        self.producto = []
        self.subtotal = 0

    def agregar_producto(self, nombre, precio):
        self.producto.append({"nombre": nombre, "precio": precio})
        self.subtotal += precio

    @abstractmethod
    def calcular_envio(self):
        pass
    @abstractmethod
    def imprimir_resumen(self):
        pass

class PedidoNacional(pedido):
    def calcular_envio(self):
        return 8000

    def imprimir_resumen(self):
        envio = self.calcular_envio()
        print("-----Pedido nacional-----")
        print(f"cliente: {self.cliente.nombre}")
        print(f"ciudad: {self.cliente.ciudad}, {self.cliente.pais} ")
        print("producto")
        for p in self.producto:
            print(f" {p['nombre']}: ${p['precio']:,}")
        print(f"subtotal: ${self.subtotal:,}")
        print(f"envío: ${envio:,}")
        print(f"total: ${self.subtotal + envio:,}")
        print("-" *30)

class pedido_internacional(pedido):
    def calcular_envio(self):
        return self.subtotal * 0.15

    def imprimir_resumen(self):
        envio = self.calcular_envio()
        print("-----pedido internacional-----")
        print(f"cliente: {self.cliente.nombre}")
        print(f"ciudad: {self.cliente.ciudad}, {self.cliente.pais}")
        print("producto:")
        for p in self.producto:
            print(f" {p['nombre']}: ${p['precio']:,}")
        print(f"Subtotal: ${self.subtotal:,}")
        print(f"envio: ${envio:,.0f} (15% del subtotal)")
        print(f"total: ${self.subtotal + envio:,.0f}")
        print("-" *30)


# Pedido nacional
cliente1 = Cliente("Carlos Méndez", "Medellín", "Colombia")
pedido1  = PedidoNacional(cliente1)
pedido1.agregar_producto("Teclado inalambrico", 120000)
pedido1.agregar_producto("Mouse inalámbrico", 85000)
pedido1.agregar_producto("cable HDMI",       35000)
pedido1.imprimir_resumen()

print()

# Pedido internacional
cliente2 = Cliente("Laura Gómez", "Miami", "Estados unidos")
pedido2  = pedido_internacional(cliente2)
pedido2.agregar_producto("Monitor",  950000)
pedido2.agregar_producto("Webcam",     210000)
pedido2.imprimir_resumen()











