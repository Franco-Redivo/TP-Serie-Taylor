# Análisis de la Serie de Taylor para e^x

Este proyecto corresponde a un trabajo práctico de la materia **Teoría de la Computación y Lenguajes**, en el cual se analizan distintas implementaciones algorítmicas de la serie de Taylor para aproximar la función exponencial \(e^x\).

---

## Implementaciones

Se desarrollaron cuatro versiones del algoritmo:

### 1️⃣ Implementación básica
- Calcula potencia y factorial en cada iteración  
- Complejidad: **O(N²)**  

---

### 2️⃣ Implementación con factorial incremental
- Reutiliza el cálculo del factorial  
- Sigue recalculando la potencia  
- Complejidad: **O(N²)**  

---

### 3️⃣ Implementación con relación recursiva
- Usa la relación entre términos consecutivos  
- Evita cálculos redundantes  
- Complejidad: **O(N)**  

---

### 4️⃣ Implementación con regla de Horner
- Reescribe la serie como un polinomio anidado  
- Minimiza operaciones  
- Complejidad: **O(N)**  

---

## Análisis realizado

Para cada implementación se realizaron:

-  Medición de tiempos de ejecución  
-  Gráficas de rendimiento (Tiempo vs N)  
-  Análisis de error respecto a `math.exp(x)`  

---

## Conclusiones principales

- Las implementaciones optimizadas reducen la complejidad de **O(N²) a O(N)**  
- La eliminación de cálculos redundantes mejora significativamente el rendimiento  
- A partir de cierto valor de N, el error deja de disminuir debido a la **precisión finita de los números en coma flotante**  
- Existe un compromiso entre **precisión y eficiencia**

---

## Tecnologías utilizadas

- Python 3  
- `math` (función de referencia)  
- `time` (medición de tiempos)  
- `matplotlib` (gráficos)  

---

## Cómo ejecutar

1. Instalar dependencias:

```bash
pip install matplotlib
```

2. Ejecutar implementaciones

```bash
python implementacion-base.py 
python implementacion-factorial.py 
python implementacion-recursiva.py 
python implementacion-horner.py
```
Cada archivo genera sus propios resultados y gráficos.

## Notas
- Para la implementación básica se recomienda utilizar valores pequeños de (N), debido a su alta complejidad
- No se incluye el entorno virtual (.venv) en el repositorio
- Los resultados pueden variar ligeramente dependiendo del hardware