class Pedido:
    def __init__(self, cliente, valorPedido, costoEnvio, distanciaKm):
        self.cliente = cliente
        self.valorPedido = valorPedido
        self.costoEnvio = costoEnvio
        self.distanciaKm = distanciaKm

        # aumentar costo de envío si la distancia > 10 km
        if self.distanciaKm > 10:
            self.costoEnvio += 5000  # aumento fijo de 5000

    # G y S
    def get_cliente(self):
        return self.cliente

    def set_cliente(self, cliente):
        self.cliente = cliente

    def get_valorPedido(self):
        return self.valorPedido

    def set_valorPedido(self, valorPedido):
        self.valorPedido = valorPedido

    def get_costoEnvio(self):
        return self.costoEnvio

    def set_costoEnvio(self, costoEnvio):
        self.costoEnvio = costoEnvio

    def get_distanciaKm(self):
        return self.distanciaKm

    def set_distanciaKm(self, distanciaKm):
        self.distanciaKm = distanciaKm

    # M.O
    def calcularTotal(self):
        return self.valorPedido + self.costoEnvio

    def aplicarDescuento(self):
        if self.valorPedido > 100000:
            self.valorPedido *= 0.9  # aplica 10% de descuento

    def mostrarFactura(self):
        print("------ FACTURA ------")
        print("Cliente:", self.cliente)
        print("Valor del pedido:", self.valorPedido)
        print("Costo de envío:", self.costoEnvio)
        print("Distancia (km):", self.distanciaKm)
        print("Total a pagar:", self.calcularTotal())
        print("---------------------")


if __name__ == "__main__":
    
    pedido1 = Pedido("Laura", 120000, 8000, 12)

    pedido1.aplicarDescuento()

    pedido1.mostrarFactura()
