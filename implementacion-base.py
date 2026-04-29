import time
import math
import matplotlib.pyplot as plt

## 1) Primera implementacion del algoritmo de la serie de Taylor
N = [10, 50, 100, 200, 500, 800, 1000, 2000]
tiempos = []
errores = []

def factorial(n):
    cont = 1
    i = 2
    while (i <= n):
        cont *= i
        i += 1
    return cont    

def primera_implementacion(x, n):
    resultado = 0
    for i in range(n):
        resultado += (x ** i) / factorial(i)
    return resultado

x = 1
real = math.exp(x)

for n in N:
    reps = 5
    total = 0
    for _ in range(reps):
        inicio = time.perf_counter()
        resultado = primera_implementacion(x, n)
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
plt.title('Tiempo vs N')
plt.grid()
plt.show()

#grafico error
plt.plot(N, errores, marker='o')
plt.xlabel('N')
plt.ylabel('Error')
plt.title('Error vs N')
plt.grid()
plt.show()