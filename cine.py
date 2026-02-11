class UsuarioStreaming:
    def __init__(self, nombre, plan):
        self.nombre = nombre
        self.plan = plan  # Básico, Estándar, Premium
        self.horasVistas = 0.0
        self.peliculasVistas = 0

    def get_nombre(self):
        return self.nombre

    def set_nombre(self, nombre):
        self.nombre = nombre

    def get_plan(self):
        return self.plan

    def set_plan(self, plan):
        self.plan = plan

    def get_horasVistas(self):
        return self.horasVistas

    def set_horasVistas(self, horas):
        self.horasVistas = horas

    def get_peliculasVistas(self):
        return self.peliculasVistas

    def set_peliculasVistas(self, cantidad):
        self.peliculasVistas = cantidad

    def verContenido(self, horas):
        self.horasVistas += horas
        self.peliculasVistas += 1

    def calcularCostoMensual(self):
        if self.plan.lower() == "básico":
            return 19900
        elif self.plan.lower() == "estándar":
            return 29900
        elif self.plan.lower() == "premium":
            return 39900
        else:
            return 0  

    def mostrarResumen(self):
        print("Usuario:", self.nombre)
        print("Plan:", self.plan)
        print("Horas vistas:", self.horasVistas)
        print("Películas vistas:", self.peliculasVistas)
        print("Costo mensual: $", self.calcularCostoMensual())
        print("Tipo de usuario:", self.tipoUsuario())

    def tipoUsuario(self):
        if self.horasVistas > 40:
            return "Usuario frecuente"
        else:
            return "Usuario casual"


if __name__ == "__main__":
    
    usuario1 = UsuarioStreaming("sebastian", "Premium")

    usuario1.verContenido(15.5)
    usuario1.verContenido(10.0)
    usuario1.verContenido(20.0)

    usuario1.mostrarResumen()
