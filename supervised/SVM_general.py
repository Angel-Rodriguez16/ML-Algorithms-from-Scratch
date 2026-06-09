"""
SVM — Implementación educativa desde cero

Este programa implementa un Support Vector Machine (SVM) de
clasificación binaria sin usar librerías de ML (e.g. scikit-learn).

El algoritmo calcula manualmente los puntos de soporte entre dos clases y resuelve 
el sistema de ecuaciones resultante con
numpy.linalg.solve para obtener los coeficientes del hiperplano
separador óptimo.

NOTA: La implementación asume datos linealmente separables en 2D
y fue desarrollada con fines académicos para comprender la base
matemática del algoritmo.
"""
import math as mt
import numpy as np
import pandas as pd
bandera=True
while bandera == True:
    try:
        archivo=input("introduce el nombre del archivo: ")
        clase=input("introduce el nombre del atributo que es la clase: ")
        clase1=input("introduce el nombre de la clase 1: ")
        clase2=input("introduce el nombre de la clase 2: ")
        clase=clase.split(',')
        elementos1 = pd.read_csv(archivo)
        clases = elementos1[clase]
        bandera=False
    #Validaciones
    except FileNotFoundError:
        print("Este archivo no se encuentra, vuelve a intentarlo.Debes escribir exactamente el nombre del archivo: ")
    except ValueError:
        print("Introduciste mal en nombre de las caracteristicas o la clase")
    except KeyError:
        print("Posiblemente ingresaste un numero en vez del nombre")
lista_ind_class1=[]
lista_ind_class2=[]
for ind, linea in enumerate(clases.values):
    print(f"ind: {ind} y linea: {linea}")
    if linea[0] == clase1:
        lista_ind_class1.append(ind)
    elif linea[0] == clase2:
        lista_ind_class2.append(ind)
print(f"lista1: {lista_ind_class1}")
lista=elementos1.iloc[lista_ind_class1]
lista2= elementos1.iloc[lista_ind_class2]
#print(f"clases:{clases}")
minimos=[]
ids=[]
distanciasp=[]
for i in lista:
    c=1
    secundaria=[]
    i=float(i)
    for x in lista2:
        x=float(x)
        dist1=mt.dist(i, x)
        secundaria.append(dist1)
        print(f"La distancia de {i} del grupo 1 con el {x} del grupo 2 es: {dist1}")
        c+=1
    mini=min(secundaria)
    minimos.append(mini)
    id=secundaria.index(mini)
    ids.append(id)
    distanciasp.append(secundaria)
minimo=min(minimos)
id2=minimos.index(minimo)
print(minimos)
print(ids)
print(minimo)
print(id2)
p_m=ids[id2]
print(distanciasp[id2][p_m])
#obtener 3er punto de soporte.
x=1
tercer=0
bandera = True
print(distanciasp[id2])
while bandera == True:
    ele1=min(distanciasp[id2])
    ele2=distanciasp[id2].index(ele1)
    if x==2:
        tercer=ele2+1
        bandera=False
    distanciasp[id2].remove(ele1)
    x+=1
print(tercer)
print(f"los valores son {lista[id2]}, {lista2[p_m]} y {lista2[tercer]}")
punto1=lista[id2].copy()
punto2=lista2[p_m].copy()
punto3=lista2[tercer].copy()
punto1.append(1)
punto2.append(1)
punto3.append(1)
print(f"p1 = {punto1}, p2: {punto2}, p3: {punto3}")
#Resolvermos el sistema de ecuaciones
A = np.array([punto1, punto2, punto3])
B = np.array([-1, 1, 1])
solucion = np.linalg.solve(A, B)
print(solucion)
