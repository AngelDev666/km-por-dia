import numpy as np
import os

class EmpresaTransporte:

    def __init__(self, vehiculos, dias):
        self.vehiculos = np.array(vehiculos, dtype=object)
        self.dias = np.array(dias, dtype=object)
        self.kilometros_recorridos = np.full((len(vehiculos), len(dias)), np.nan, dtype=float)

    def cargar_datos(self, archivo):
        with open(archivo, "r") as f:
            lineas = f.readlines()

        header = lineas[0].strip().split(";")[1:]
        self.dias = np.array(header, dtype=object)

        for i, linea in enumerate(lineas[1:]):
            datos = linea.strip().split(";")
            self.vehiculos[i] = datos[0]
            for j, valor in enumerate(datos[1:]):
                if valor == "":
                    self.kilometros_recorridos[i, j] = np.nan
                else:
                    self.kilometros_recorridos[i, j] = float(valor)

    def promedios(self):
        promedio_vehiculo = np.nanmean(self.kilometros_recorridos, axis=1)
        promedio_dia = np.nanmean(self.kilometros_recorridos, axis=0)

        print("Promedio por vehículo:", promedio_vehiculo)
        print("Promedio por día:", promedio_dia)


empresa = EmpresaTransporte(["v1","v2","v3"], ["d1","d2","d3"])
empresa.cargar_datos("/content/drive/MyDrive/archivos_texto/recorridos_vehiculos.txt")
empresa.promedios()
