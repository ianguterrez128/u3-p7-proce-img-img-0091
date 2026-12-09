# CBTIS 128 - JAGUARES
# Alumno: Ian Gutierrez Saucedo
# NC: 0091
# Numero de lista: 25
# Especialidad: Inteligencia Artificial
# Asignatura: Soluciona problemas de Vision Artificial
# Docente: ELISEO NAVA
# UIII Act. 7 - Procesamiento de imagenes mediante filtros Sobel
# Figura utilizada: Figura de cruz

import numpy as np
import matplotlib.pyplot as plt
import os

from skimage import draw


def cargar_imagen():
    """Genera una figura de cruz."""

    imagen = np.zeros(
        (100, 100),
        dtype=np.uint8
    )

    rr1, cc1 = draw.line(50, 10, 50, 90)
    rr2, cc2 = draw.line(10, 50, 90, 50)

    imagen[rr1, cc1] = 255
    imagen[rr2, cc2] = 255

    print("Figura de cruz generada correctamente.")

    return imagen


def obtener_espectro(imagen):
    """Obtiene el espectro de frecuencia."""

    transformada = np.fft.fft2(imagen)

    espectro = np.fft.fftshift(transformada)

    magnitud = 20 * np.log(
        np.abs(espectro) + 1
    )

    return magnitud


def aplicar_filtro_frecuencia(imagen, kernel):
    """Aplica un filtro en el dominio de la frecuencia."""

    alto, ancho = imagen.shape

    kernel_ampliado = np.zeros(
        (alto, ancho)
    )

    kh, kw = kernel.shape

    kernel_ampliado[:kh, :kw] = kernel

    kernel_ampliado = np.roll(
        kernel_ampliado,
        -(kh // 2),
        axis=0
    )

    kernel_ampliado = np.roll(
        kernel_ampliado,
        -(kw // 2),
        axis=1
    )

    fft_imagen = np.fft.fft2(imagen)

    fft_kernel = np.fft.fft2(kernel_ampliado)

    resultado = np.fft.ifft2(
        fft_imagen * fft_kernel
    )

    resultado = np.real(resultado)

    return resultado


def normalizar_visualizacion(imagen):
    """Normaliza los valores para visualizacion."""

    imagen = np.abs(imagen)

    imagen = imagen / (
        np.max(imagen) + 1e-10
    )

    imagen = imagen * 255

    return imagen.astype(np.uint8)


def guardar_grafica(figura, nombre_archivo):
    """Guarda los resultados de la practica."""

    os.makedirs(
        "resultados-img-0091",
        exist_ok=True
    )

    ruta = os.path.join(
        "resultados-img-0091",
        nombre_archivo
    )

    figura.savefig(
        ruta,
        dpi=150,
        bbox_inches="tight"
    )

    print("Resultado guardado:", ruta)