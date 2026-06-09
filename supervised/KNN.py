import pandas as pd
import math as mt
from collections import Counter
bandera=True
while bandera==True:
    try:
        #Se pide el nombre del archivo y caracteristicas ya que será un programa general
        archivo=input("introduce el nombre del archivo: ")
        caracteristicas=input("introduce una lista con los nombres de las caracteristicas \n que usarás: ")
        clase=input("introduce el nombre del atributo que es la clase: ")
        clase=clase.split(',')
        caracteristicas=caracteristicas.split(",")
        elementos = pd.read_csv(archivo, usecols = caracteristicas)
        bandera=False
    #Validaciones
    except FileNotFoundError:
        print("Este archivo no se encuentra, vuelve a intentarlo.Debes escribir exactamente el nombre del archivo: ")
    except ValueError:
        print("Introduciste mal en nombre de las caracteristicas")
c=len(elementos)
bandera1=True
while bandera1==True:
    k=input("introduce el valor k, si tus clases son pares, de preferencia usa un k impar y viceversa: ")
    try:
        k=int(k)
        if k not in range(1,c+1):
            print("el tamaño debe ser entre 1 y el numero de datos.")
        else:
            bandera1=False
    except ValueError:
        print("Estás introduciendo un número decimal o una letra.")
dato=pd.DataFrame(columns=caracteristicas, index=range(1))
bandera2=True
distancias=[]
while bandera2==True:
    datos2=[]
    try:
        datos=input("introduce una lista con los valores del dato: ")
        datos=datos.split(',')
        for elemento in datos:
            elemento=float(elemento)
            datos2.append(elemento)
        for i in range(c):
            x=elementos.iloc[i]
            dist1=mt.dist(x, datos2)
            distancias.append(dist1)
        bandera2=False
    except ValueError:
        print("Los valores deben ser numericos y debe tener el mismo numero de atributos")
print(f"distancia1:{len(distancias)}")
c=0
distancias2=distancias.copy()
vecinos=[]
indices=[]
while c<k:
    ele=min(distancias2)
    ind=distancias.index(ele)
    distancias2.remove(ele)
    indices.append(ind)
    vecinos.append(ele)
    c+=1
print(f"las {k} distancias mas cortas son: {vecinos}")
print(f"los indices son: {indices}")
clases = pd.read_csv(archivo, usecols = clase)
cercanos=clases[clase[0]].iloc[indices].tolist()
resultados=Counter(cercanos)
resultado=resultados.most_common(1)
print(f"La clase del nuevo dato es {(resultado[0][0])}")