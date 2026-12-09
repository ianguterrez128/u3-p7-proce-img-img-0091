# CBTIS 128 - JAGUARES
# Alumno: Ian Gutierrez Saucedo
# NC: 0091
# UIII Act. 7 - Magnitud del gradiente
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

sobel_x = np.array([
    [-1, 0, 1],
    [-2, 0, 2],
    [-1, 0, 1]
])

sobel_y = np.array([
    [-1, -2, -1],
    [ 0,  0,  0],
    [ 1,  2,  1]
])

gradiente_x = aplicar_filtro_frecuencia(
    imagen,
    sobel_x
)

gradiente_y = aplicar_filtro_frecuencia(
    imagen,
    sobel_y
)

magnitud = np.sqrt(
    gradiente_x ** 2 +
    gradiente_y ** 2
)

magnitud = normalizar_visualizacion(
    magnitud
)

figura, ejes = plt.subplots(
    1, 3,
    figsize=(15, 5)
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
    magnitud,
    cmap="gray"
)

ejes[1].set_title(
    "Magnitud del gradiente"
)

ejes[1].axis("off")

ejes[2].imshow(
    magnitud,
    cmap="gray"
)

ejes[2].set_title(
    "Deteccion de bordes"
)

ejes[2].axis("off")

plt.tight_layout()

guardar_grafica(
    figura,
    "04_comparacion_magnitud_gradiente.png"
)

plt.show()