import time
import numpy as np
from PIL import Image

inicio = time.perf_counter()

# 1. Cargar imagen y convertir a array NumPy (asegurando 3 canales RGB)
img = Image.open("data/cria-leopardo-nieves.png").convert("RGB")
arr = np.array(img)

# Aplanar la imagen a una lista de píxeles (N, 3) para contar colores
pixeles = arr.reshape(-1, 3)

# Obtener colores únicos y cuántas veces aparece cada uno
colores_unicos, conteos = np.unique(pixeles, axis=0, return_counts=True)

# Ordenar de mayor a menor frecuencia
indices_ordenados = np.argsort(conteos)[::-1]
top_10_colores = colores_unicos[indices_ordenados[:10]]
top_10_conteos = conteos[indices_ordenados[:10]]

print(f"Color RGB más frecuente: {top_10_colores[0]} (aparece {top_10_conteos[0]} veces)")

# 2. Reemplazar los 10 colores más frecuentes por azul (0, 0, 255)
arr_modificado = arr.copy()
mascara = np.zeros(arr.shape[:2], dtype=bool)

for color in top_10_colores:
    mascara |= np.all(arr == color, axis=-1)

arr_modificado[mascara] = [0, 0, 255]

# Guardar la imagen resultante
img_modificada = Image.fromarray(arr_modificado)
img_modificada.save("data/cria-leopardo-nieves-azul.png")

fin = time.perf_counter()
print(f"Tiempo de ejecución: {fin - inicio:.4f} segundos")

# Mostrar la imagen en el visor de fotos de Windows
img_modificada.show()
