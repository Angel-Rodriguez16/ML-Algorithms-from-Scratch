#¡ESTE PROGRAMA PEDIRA LA ENTRADAS DEL USUARIO Y USARA TODOS LOS DATOS DEL ARCHIVO PARA CREAR LOS CLUESTERS
#O SEA, NO TENDRÁ DATOS DE ENTRENAMIENTO Y PRUEBA, SE PUEDE MODIFICAR POR INSTRUCCIONES DEL MAESTRO!
import pandas as pd
import math as mt
#introducimos el archivo y las caracteristicas que se usarán y las validamos
bandera=True
while bandera==True:
    try:
        #Se pide el nombre del archivo y caracteristicas ya que será un programa general
        archivo=input("introduce el nombre del archivo: ")
        caracteristicas=input("introduce una lista con los nombres de las caracteristicas \n que usarás: ")
        caracteristicas=caracteristicas.split(",")
        elementos = pd.read_csv(archivo, usecols = caracteristicas)
        #c1= len(elementos3)
        #c2=c1*0.2
        #c3=round(c2)
        #print(c3)
        elementos3 = pd.DataFrame(columns=caracteristicas)
        bandera=False
    #Validaciones
    except FileNotFoundError:
        print("Este archivo no se encuentra, vuelve a intentarlo.Debes escribir exactamente el nombre del archivo: ")
    except ValueError:
        print("Introduciste mal en nombre de las caracteristicas")
c=len(elementos)
bandera1=True
#introducimos el tamaño minimo y el epsilon y validamos.
#TAMAÑO
while bandera1==True:
    tamaño=input("introduce el tamaño minimo de los clusters, debe ser un numero entero: ")
    try:
        tamaño=int(tamaño)
        if tamaño not in range(1,c+1):
            print("el tamaño debe ser entre 1 y el numero de datos.")
        else:
            bandera1=False
    except ValueError:
        print("Estás introduciendo un número decimal o una letra.")
#EPSILON
bandera2=True
while bandera2==True:
    epsilon=input("introduce epsilon, puede ser decimal: ")
    try:
        epsilon=float(epsilon)
        bandera2=False
    except ValueError:
        print("Estás introduciendo una letra o caracter invalido.")
print(elementos)
print(f"epsilon: {epsilon}")
print(f"tamaño: {tamaño}")
#Creamos pcentrales, se le introduce el indice de dos valores si estos cumplen con epsilon
pcentrales=[]
#Recorremos desde la primera fila del DataFrame y comparamos con cada uno de los demas.
for i in range(c-1):
    for x in range(i+1,c):
        elemento1=elementos.iloc[i] 
        elemento2=elementos.iloc[x]
        distancia=mt.dist(elemento1, elemento2)
        if distancia <= epsilon:
            pcentrales.append(i)
            pcentrales.append(x)
        else:
            pass
#print(pcentrales)
#Vamos a contar cuantos puntos tiene al alcance cada fila por medio de su indice, que está guardado en pcentrales
#creamos listas para los indices de puntos, centrales, fronterizos y ruido
centrales=[]
fronterizos=[]
ruido=[]
for j in range(c):
    contador1=0
    for k in pcentrales:
        if j == k:
            contador1+=1
        else:
            pass
    if contador1 >= tamaño:
        centrales.append(j)
    elif contador1 in range(1, tamaño):
        fronterizos.append(j)
    else:
        ruido.append(j)
#print(f"centrales: {centrales}\n fronterizos: {fronterizos}\n ruido: {ruido}")
#Crearemos una copia para imprimir los centrales en caso de ser necesario
centrales2=centrales
#Creamos una lista que contendra listas donde estarán los indices de las filas que pertenecerán a los clusters
clusters=[]
grupo1=[]
#mientras centrales sea mayor a 1 entonces seguimos creando grupos
while len(centrales) > 1:
    grupo=[]
    primero=centrales[0]
    centrales.remove(primero)
    grupo.append(primero)
    for i in grupo:
        for x in range(c): 
            if x != i:
                ele1=elementos.iloc[i]
                ele2=elementos.iloc[x]
                distancia=mt.dist(ele1, ele2)
                if distancia <= epsilon and x not in grupo:
                    grupo.append(x)
                    grupo1.append(x)
                    try:
                        centrales.remove(x)
                    except ValueError:
                        pass
                else: 
                    pass
    #print(grupo)
    #print(f"el grupo tiene {len(grupo)} elementos.")
    clusters.append(grupo)
print(clusters)
contador2=0
for i in clusters:
    print(f"los elementos en el cluster {contador2} son \n {elementos.iloc[i]}")
    contador2+=1
