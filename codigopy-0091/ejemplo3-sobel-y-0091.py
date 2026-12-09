# CBTIS 128 - JAGUARES
# Alumno: Ian Gutierrez Saucedo
# NC: 0091
# UIII Act. 7 - Filtro Sobel Y
# Imagen: Figura de cruz

import numpy as np
import matplotlib.pyplot as plt

from funciones_frecuencia_0091 import (
    cargar_imagen,
    aplicar_filtro_frecuencia,
    normalizar_visualizacion,
    guardar_grafica
)


imagen = cargar_imagen()

sobel_y = np.array([
    [-1, -2, -1],
    [ 0,  0,  0],
    [ 1,  2,  1]
])

resultado = aplicar_filtro_frecuencia(
    imagen,
    sobel_y
)

resultado = normalizar_visualizacion(
    resultado
)

figura, ejes = plt.subplots(
    1, 2,
    figsize=(12, 5)
)

ejes[0].imshow(
    imagen,
    cmap="gray"
)

ejes[0].set_title(
    "Figura de cruz original(25)"
)

ejes[0].axis("off")

ejes[1].imshow(
    resultado,
    cmap="gray"
)

ejes[1].set_title(
    "Filtro Sobel Y"
)

ejes[1].axis("off")

plt.tight_layout()

guardar_grafica(
    figura,
    "03_sobel_y.png"
)

plt.show()