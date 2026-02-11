
class Persona:
    
    def __init__(self, nombre, peso, estatura):
        self.nombre = nombre
        self.peso = peso
        self.estatura = estatura

    def calcular_imc(self):
        return self.peso / (self.estatura ** 2)

    def clasificacion_imc(self):
        imc = self.calcular_imc()
        if imc < 18.5:
            return "Bajo peso"
        elif 18.5 <= imc < 24.9:
            return "Normal"
        elif 25 <= imc < 29.9:
            return "Sobrepeso"
        else:
            return "Obesidad"

    def mostrar_info(self):
        imc = self.calcular_imc()
        print(f"Nombre: {self.nombre}")
        print(f"Peso: {self.peso} kg")
        print(f"Estatura: {self.estatura} m")
        print(f"IMC: {imc:.2f}")
        print(f"Clasificación: {self.clasificacion_imc()}")


if __name__ == "__main__":
    
    nombre = input("Ingrese su nombre: ")
    peso = float(input("Ingrese su peso en kilogramos: "))
    estatura = float(input("Ingrese su estatura en metros: "))

    persona = Persona(nombre, peso, estatura)

    persona.mostrar_info()

