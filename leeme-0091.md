# UIII Act. 7: Filtros Sobel en el dominio de la frecuencia
## - Alumno: Ian Gutierrez Saucedo
## - Número de Control (NC): 0091
## - Asignatura: Soluciona problemas de Visión Artificial
## - Especialidad: Inteligencia Artificial (3er semestre)
## - Número de lista: 25
## - Imagen: Figura de cruz (+)
# 1. Estructura de carpetas y archivos
## 1. codigopy-0091/ - Scripts de procesamiento en el dominio de la frecuencia.
## 2. resultados-img-0091/ - Gráficas generadas durante el procesamiento.
## 3. requirements.txt - Librerías necesarias para ejecutar el proyecto.
## 4. leeme-0091.md - Documentación y descripción de los resultados.
# 2. Resultados e imágenes
# 1. Imagen original y espectro de frecuencia
## La imagen original consiste en una figura de cruz (+) de 100 × 100 píxeles, generada mediante NumPy y Scikit-image.
![alt text](image.png)
# 2. Filtro Sobel X
## Detecta cambios horizontales de intensidad mediante la derivada parcial respecto a X.
![alt text](image-1.png)
# 3. Filtro Sobel Y
## Detecta cambios verticales de intensidad mediante la derivada parcial respecto a Y.
![alt text](image-2.png)
# 4. Magnitud del Gradiente
## Combina ambas respuestas direccionales mediante G=Gx2+Gy2.
![alt text](image-3.png)
# 3. Actividad de Reforzamiento
## Diferencia en el espectro respecto a una foto real: Una foto real tiene frecuencias dispersas; la onda senoidal concentra su energía en 4 picos puntuales simétricos.
## Necesidad de cv2.normalize: Las derivadas producen valores negativos y mayores a 255; normalizar escala los valores absolutos al rango [0, 255].
## Diferencia entre Gx+Gy y Gx2+Gy2: La suma directa puede cancelar gradientes opuestos; la magnitud euclidiana preserva todos los cambios.
