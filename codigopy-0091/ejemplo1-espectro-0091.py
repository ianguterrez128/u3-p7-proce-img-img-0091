# CBTIS 128 - JAGUARES
# Alumno: Ian Gutierrez Saucedo
# NC: 0091
# UIII Act. 7 - Espectro de frecuencia
# Imagen: Figura de cruz

import matplotlib.pyplot as plt

from funciones_frecuencia_0091 import (
    cargar_imagen,
    obtener_espectro,
    guardar_grafica
)


imagen = cargar_imagen()

espectro = obtener_espectro(imagen)

figura, ejes = plt.subplots(
    1, 2,
    figsize=(12, 5)
)

ejes[0].imshow(
    imagen,
    cmap="gray"
)

ejes[0].set_title(
    "Figura de cruz original (25)"
)

ejes[0].axis("off")

ejes[1].imshow(
    espectro,
    cmap="gray"
)

ejes[1].set_title(
    "Espectro de frecuencia"
)

ejes[1].axis("off")

plt.tight_layout()

guardar_grafica(
    figura,
    "01_imagen_y_espectro.png"
)

plt.show()