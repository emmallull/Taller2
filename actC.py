import numpy as np
from tqdm import tqdm

num_matrices = 100
tamano = 100  

# Generar 100 matrices aleatorias
matrices = [np.random.rand(tamano, tamano) for _ in range(num_matrices)]

total_operaciones = (num_matrices * (num_matrices - 1)) // 2

with tqdm(total=total_operaciones, desc="Multiplicando matrices") as barra:
    for i in range(num_matrices):
        for j in range(i + 1, num_matrices):
            resultado = np.dot(matrices[i], matrices[j])
            barra.update(1)

print("Multiplicaciones completadas.")