import numpy as np
matriz=np.array([
    [0.5,0,0.5],
    [1,0,0],
    [0.3,0.6,0.1]
                ])

suma_filas = matriz.sum(axis=1)
print("Suma por filas:", suma_filas)

#Cambio PAULA
suma_columnas = matriz.sum(axis=0)
print("Suma por filas:", suma_columnas)
