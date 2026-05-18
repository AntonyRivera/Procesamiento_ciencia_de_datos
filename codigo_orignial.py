# Libreria time para medir el tiempo de ejecución
import time
# Definimimos el inicio de medición de tiempo
inicio = time.time()

# Funcion para calcular numeros primos
def es_primo(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
# Lista para almacenar los numeros primos
primos = []
# Iteramos desde 2 hasta 1000000 para encontrar los numeros primos
for numero in range(2, 100001):
    if es_primo(numero):
        primos.append(numero)

# Definimos el final de medición de tiempo
fin = time.time()

# Imprimimos el tiempo de ejecución
print(f"Tiempo de ejecución: {fin - inicio} segundos")