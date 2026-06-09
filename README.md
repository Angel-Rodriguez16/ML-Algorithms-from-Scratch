# ML Algorithms from Scratch 🤖

Machine learning algorithms built **from scratch in pure Python**, without using ML libraries like scikit-learn. Developed during the 5th semester of Intelligent Computing Engineering (Ingeniería en Computación Inteligente) at the Facultad de Ingeniería Mecánica y Eléctrica, Universidad de Colima.

The goal of each implementation was to understand the math behind the algorithm before relying on high-level tools.

---

## Algorithms

### Supervised (`supervised/`)

| File | Algorithm | Compatible dataset |
|---|---|---|
| `KNN.py` | K-Nearest Neighbors | Any numerical CSV |
| `SVM_general.py` | Support Vector Machine (optimal hyperplane) | Any CSV with 2 classes |
| `OneR.py` | One Rule (OneR) | Any categorical CSV |

### Unsupervised (`unsupervised/`)

| File | Algorithm | Compatible dataset |
|---|---|---|
| `Kmedias.py` | K-Means Clustering | `Iris.csv` |
| `DBSCAN.py` | Density-Based Spatial Clustering | Any numerical CSV |

---

## Algorithm details

### KNN — K-Nearest Neighbors
Given a new data point, computes its Euclidean distance to every example in the dataset and assigns the most frequent class among the K nearest neighbors. Interactive: prompts for the CSV file, features to use, K value, and the new point to classify.

**Input:** CSV file + features + K + new data point  
**Output:** predicted class for the new point

### SVM — Support Vector Machine
Binary classification via maximum-margin hyperplane. The algorithm:
1. Computes distances between all points of both classes.
2. Identifies the 3 support points (closest across classes).
3. Solves the resulting system of equations with `numpy.linalg.solve` to obtain the separating hyperplane coefficients.

> **Note:** Assumes linearly separable 2D data. Built for educational purposes to understand the mathematical foundation of SVMs. For production use, see `sklearn.svm.SVC`.

**Input:** CSV file + class attribute name + names of the 2 classes  
**Output:** hyperplane coefficients `[w1, w2, b]`

### OneR
Generates a single classification rule based on the attribute with the lowest error rate. Discretizes numerical features into bins and assigns the most frequent class per bin. Selects the attribute that produces the fewest classification errors.

**Input:** CSV file + features + class attribute + number of bins  
**Output:** rule attribute + bin → class mapping

### K-Means Clustering
Iteratively groups data into K clusters. Splits the dataset 80/20 into training and test sets, picks random initial centroids, and recalculates them until convergence (tolerance < 0.001). Evaluates classification accuracy on the test set.

**Dataset:** `Iris.csv` (hardcoded, editable in source)  
**Output:** final centroids + test point assignments + accuracy %

### DBSCAN
Density-based clustering algorithm. Classifies each point as *core*, *border*, or *noise* based on a radius epsilon and a minimum neighborhood size. Does not require defining K in advance.

**Input:** CSV file + features + minimum size + epsilon  
**Output:** discovered clusters with their elements

---

## Included datasets (`datasets/`)

| File | Description |
|---|---|
| `Iris.csv` | Classic flower classification dataset (150 samples, 3 classes) |
| `wine.csv` | Wine classification by chemical features |
| `bill.csv` | Restaurant tipping dataset |
| `ESL.csv` | Small auxiliary dataset |

---

## Requirements

```
Python 3.8+
pandas
numpy
```

```bash
pip install pandas numpy
```

---

## Quick start

Most programs are interactive. Example with KNN:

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

## Project structure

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
│   └── SVM_general.py
└── unsupervised/
    ├── Kmedias.py
    └── DBSCAN.py
```

---

## Academic context

Developed for the **Machine Learning** course, 5th semester — Ingeniería en Computación Inteligente  
Facultad de Ingeniería Mecánica y Eléctrica, Universidad de Colima · 2024