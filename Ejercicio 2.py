from abc import ABC, abstractmethod
import random

class Sensor(ABC):
    def __init__(self, ubicacion):
        self.ubicacion = ubicacion

    @abstractmethod
    def leer_dato(self):
        pass

    @abstractmethod
    def mostrar_alerta(self, umbral):
        pass


class SensorTemperatura(Sensor):
    def leer_dato(self):
        self.lectura = round(random.uniform(15, 45), 1)
        print(f"Ubicación: {self.ubicacion} | Temperatura: {self.lectura} grados")

    def mostrar_alerta(self, umbral):
        if self.lectura > umbral:
            print(f"ALERTA: {self.lectura} grados supera el umbral de {umbral} grados")
        else:
            print(f"PERFECTO: {self.lectura} grados está dentro del rango")
        print("-" *30)


class SensorHumedad(Sensor):
    def leer_dato(self):
        self.lectura = round(random.uniform(20, 95), 1)
        print(f"Ubicación: {self.ubicacion} | Humedad: {self.lectura}%")

    def mostrar_alerta(self, umbral):
        if self.lectura > umbral:
            print(f"ALERTA: {self.lectura}% supera el umbral de {umbral}%")
        else:
            print(f"PERFECTO: {self.lectura}% está dentro del rango")
        print ("-" *30)


st1 = SensorTemperatura("Sala de servidores")
st2 = SensorTemperatura("Almacén exterior")
sh1 = SensorHumedad("Bodega de granos")
sh2 = SensorHumedad("Invernadero norte")

for _ in range(2):
    st1.leer_dato()
    st1.mostrar_alerta(30)

    st2.leer_dato()
    st2.mostrar_alerta(38)

    sh1.leer_dato()
    sh1.mostrar_alerta(70)

    sh2.leer_dato()
    sh2.mostrar_alerta(80)