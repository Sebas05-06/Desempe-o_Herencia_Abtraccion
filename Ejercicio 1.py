from abc import ABC, abstractmethod

class Empleado(ABC):
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def calcular_salario(self):
        pass

class Operario(Empleado):
    def __init__(self, nombre, horas_trabajadas, valor_hora):
        super().__init__(nombre)
        self.horas_trabajadas = horas_trabajadas
        self.valor_hora = valor_hora


    def calcular_salario(self):
        total = self.horas_trabajadas * self.valor_hora
        print(f"Empleado: {self.nombre}")
        print(f"Horas: {self.horas_trabajadas}h")
        print(f"Valor/h: ${self.valor_hora:}")
        print(f"Salario: ${total:}")
        print("-"*30)
        return total


operario1 = Operario("Juan Sebastian Estrada",168,7959)
operario2 = Operario("Miguel Angel Toro",192,10000)

operario1.calcular_salario()
operario2.calcular_salario()