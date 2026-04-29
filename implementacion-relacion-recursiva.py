import time
import math
import matplotlib.pyplot as plt

# 2) Implementacion con relacion recursiva
N = [10, 100, 1000, 5000, 10000, 20000, 50000, 100000, 200000, 500000, 1000000]
tiempos = []
errores = []

def factorial(n):
    cont = 1
    i = 2
    while (i <= n):
        cont *= i
        i += 1
    return cont    

def tercera_implementacion(x, n):
    termino = 1
    resultado = 1

    for i in range(1, n):
        termino *= x / i
        resultado += termino
    return resultado


x = 1
real = math.exp(x)
for n in N:
    reps = 5
    total = 0
    for _ in range(reps):
        inicio = time.perf_counter()
        resultado = tercera_implementacion(x, n)
        fin = time.perf_counter()
        total += (fin - inicio)
    tiempo_promedio = total / reps
    tiempos.append(tiempo_promedio)
    error = abs(real - resultado)
    errores.append(error)
    print(f"Resultado para N={n}: {resultado}")
    print(f"Error para N={n}: {errores[-1]}")

# Grafico tiempo
plt.plot(N, tiempos, marker='o')
plt.xlabel('N')
plt.ylabel('Tiempo (s)')
plt.title('Tiempo de ejecución de la implementación con relación recursiva')
plt.grid()
plt.show()

# Grafico error
plt.plot(N, errores, marker='o')
plt.xlabel('N')
plt.ylabel('Error')
plt.title('Error de la implementación con relación recursiva')
plt.grid()
plt.show()