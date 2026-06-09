# ML Algorithms from Scratch 🤖

Implementaciones de algoritmos de aprendizaje máquina construidas **desde cero en Python puro**, sin usar librerías de ML como scikit-learn. Desarrolladas durante el 5to semestre en la carrera de Ingeniería en Computación, Facultad de Ingeniería Mecánica y Eléctrica, Universidad de Colima.

El objetivo de cada implementación fue entender la matemática detrás del algoritmo antes de usar herramientas de alto nivel.

---

## Algoritmos implementados

### Supervisados (`supervised/`)

| Archivo | Algoritmo | Dataset compatible |
|---|---|---|
| `KNN.py` | K-Nearest Neighbors | Cualquier CSV numérico |
| `SVM_general.py` | Support Vector Machine (hiperplano óptimo) | Cualquier CSV con 2 clases |
| `SVM1.py` | SVM — versión inicial con datos fijos | — (datos hardcodeados) |
| `SVM_CG.py` | SVM — búsqueda de puntos de soporte | — (datos hardcodeados) |
| `OneR.py` | One Rule (OneR) | Cualquier CSV categórico |

### No supervisados (`unsupervised/`)

| Archivo | Algoritmo | Dataset compatible |
|---|---|---|
| `Kmedias.py` | K-Means Clustering | `Iris.csv` |
| `DBSCAN.py` | Density-Based Spatial Clustering | Cualquier CSV numérico |

---

## Detalles por algoritmo

### KNN — K-Nearest Neighbors
Clasificador que dado un nuevo punto calcula su distancia euclidiana a todos los ejemplos del dataset y asigna la clase más frecuente entre los K vecinos más cercanos. El programa es interactivo: solicita el archivo CSV, las características a usar, el valor de K y los datos del nuevo punto a clasificar.

**Entrada:** archivo CSV + características + K + dato nuevo  
**Salida:** clase predicha para el nuevo dato

### SVM — Support Vector Machine
Implementación del hiperplano de máximo margen para clasificación binaria. El algoritmo:
1. Calcula las distancias entre todos los puntos de ambas clases.
2. Identifica los 3 puntos de soporte (los más cercanos entre clases).
3. Resuelve el sistema de ecuaciones con `numpy.linalg.solve` para obtener los coeficientes del hiperplano separador.

`SVM_CG.py` y `SVM1.py` son versiones de desarrollo con datos hardcodeados.  
`SVM_general.py` es la versión final generalizada que acepta cualquier CSV con 2 clases.

**Entrada:** archivo CSV + nombre del atributo clase + nombres de las 2 clases  
**Salida:** coeficientes del hiperplano `[w1, w2, b]`

### OneR
Genera una regla de clasificación basada en el atributo con menor error. Discretiza las características numéricas en etiquetas y para cada etiqueta asigna la clase más frecuente. Elige el atributo que produce menos errores de clasificación.

**Entrada:** archivo CSV + características + clase + número de etiquetas  
**Salida:** atributo regla + mapeo etiqueta → clase

### K-Means Clustering
Agrupa los datos en K clusters iterativamente. Separa el dataset en 80% entrenamiento / 20% prueba, selecciona centroides iniciales al azar y los recalcula hasta convergencia (tolerancia < 0.001). Finalmente evalúa el porcentaje de efectividad sobre los datos de prueba.

**Dataset:** `Iris.csv` (hardcodeado, modificable en el código)  
**Salida:** centroides finales + asignación de puntos de prueba + % efectividad

### DBSCAN
Algoritmo de clustering basado en densidad. Clasifica cada punto como *central*, *fronterizo* o *ruido* según un radio epsilon y un tamaño mínimo de vecindad. No requiere definir K de antemano.

**Entrada:** archivo CSV + características + tamaño mínimo + epsilon  
**Salida:** clusters encontrados con sus elementos

---

## Datasets incluidos (`datasets/`)

| Archivo | Descripción |
|---|---|
| `Iris.csv` | Dataset clásico de clasificación de flores (150 muestras, 3 clases) |
| `wine.csv` | Dataset de clasificación de vinos por características químicas |
| `bill.csv` | Dataset de propinas en restaurantes |
| `ESL.csv` | Dataset auxiliar pequeño |

---

## Requisitos

```
Python 3.8+
pandas
numpy
```

Instalación:
```bash
pip install pandas numpy
```

---

## Uso rápido

La mayoría de los programas son interactivos. Ejemplo con KNN:

```bash
cd supervised
python KNN.py
# > introduce el nombre del archivo: ../datasets/Iris.csv
# > introduce una lista con los nombres de las características: SepalLengthCm,SepalWidthCm
# > introduce el nombre del atributo que es la clase: Species
# > introduce el valor k: 3
# > introduce una lista con los valores del dato: 5.1,3.5
# La clase del nuevo dato es Iris-setosa
```

---

## Estructura del proyecto

```
ml-algorithms-from-scratch/
├── README.md
├── datasets/
│   ├── Iris.csv
│   ├── wine.csv
│   ├── bill.csv
│   └── ESL.csv
├── supervised/
│   ├── KNN.py
│   ├── OneR.py
│   ├── SVM1.py
│   ├── SVM_CG.py
│   └── SVM_general.py
└── unsupervised/
    ├── Kmedias.py
    └── DBSCAN.py
```

---

## Contexto académico

Desarrollado en la materia de **Aprendizaje Máquina**, 5to semestre — Ingeniería en Computación  
Facultad de Ingeniería Mecánica y Eléctrica, Universidad de Colima · 2024
