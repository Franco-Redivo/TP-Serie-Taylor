import time
import math
import matplotlib.pyplot as plt

#2) Implementacion utilizando regla de Horner
N = [10, 100, 1000, 10000, 50000, 100000, 200000, 500000, 1000000]
tiempos = []
errores = []

def factorial(n):
    cont = 1
    i = 2
    while (i <= n):
        cont *= i
        i += 1
    return cont   

def cuarta_implementacion(x, n):
    resultado = 1
    for i in range(n-1, 0, -1):
        resultado = 1 + (x / i) * resultado
    return resultado

x = 1
real = math.exp(x)

for n in N:
    reps = 5
    total = 0
    for _ in range(reps):
        inicio = time.perf_counter()
        resultado = cuarta_implementacion(x, n)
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
plt.title('Tiempo de ejecución de la implementación con regla de Horner')
plt.grid()
plt.show()

# Grafico error
plt.plot(N, errores, marker='o')
plt.xlabel('N')
plt.ylabel('Error')
plt.title('Error de la implementación con regla de Horner')
plt.grid()
plt.show()