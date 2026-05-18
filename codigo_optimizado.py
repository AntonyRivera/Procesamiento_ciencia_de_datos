# codigo_optimizado.py

import math
import time

import numpy as np


def es_primo(numero):
    """
    Determina si un número es primo.
    """

    if numero < 2:
        return False

    limite = int(math.sqrt(numero)) + 1

    for divisor in range(2, limite):

        if numero % divisor == 0:
            return False

    return True


# Inicio de medición
inicio = time.time()

# NumPy array
numeros = np.arange(2, 100001)

# List comprehension
numeros_primos = [numero for numero in numeros if es_primo(numero)]

# Fin de medición
fin = time.time()

tiempo_total = fin - inicio

print(f"Cantidad de números primos encontrados: {len(numeros_primos)}")
print(f"Tiempo total de ejecución: {tiempo_total:.4f} segundos")
