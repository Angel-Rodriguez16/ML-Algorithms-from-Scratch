import pandas as pd
import math as mt
import warnings
#Lectura y elección de caracteristicas
caracteristicas = ["SepalLengthCm" ,"SepalWidthCm", "PetalLengthCm" , "PetalWidthCm"]
elementos = pd.read_csv("Iris.csv", usecols = caracteristicas)
e_prueba=pd.DataFrame(columns=caracteristicas)
#suprimir advertencia
warnings.simplefilter(action='ignore', category=FutureWarning)
#separación de grupos: entrenamiento y prueba
#Primero elegimos 20% de elementos al azar de cada especie y lo agregamos a prueba
n_p=elementos.iloc[0:49].sample(n=10)   
e_prueba=pd.concat([e_prueba, n_p])
m_p=elementos.iloc[50:99].sample(n=10)
e_prueba=pd.concat([e_prueba, m_p])
w_p=elementos.iloc[100:149].sample(n=10)
e_prueba=pd.concat([e_prueba, w_p])
#Sacamos los indices de los elementos prueba en forma de lista
indices=e_prueba.index.tolist()
#Eliminamos los elementos con esos indices (serán los elementos de "prueba") y creamos el grupo entrenamiento
e_entrenamiento=elementos.drop(indices)
c=len(e_entrenamiento)
#solicitamos K
bandera=True
while bandera==True:
    k=input("ingresa el valor k (un entero positivo): ")
    try:
        k=int(k)
        if k not in range(1,c+1):
            print(f"Debe seleccionar un valor de 1 a {c}, tal vez debas darle un repaso al tema Kmedias")
        else:
            bandera=False
    except ValueError:
        print("Un numero entero no tiene punto decimal o puede que no sepas la diferencia entre numero y letra")
centroides=e_entrenamiento.sample(n=k)
centroides=centroides.sort_index()
#creamos una lista de listas con los indices de cada grupo
grupos=[]
#clase es para las pruebas.
clases=[]
num_cen=len(centroides)
coincidencia=False
for j in range(k):
        clase=[]
        grupo_n=[]
        clases.append(clase)
        grupos.append(grupo_n)
print(centroides)
while coincidencia==False:
    #en medias se guardaran las medias aritmeticas o nuevos centroides
    medias=pd.DataFrame(columns=caracteristicas)
    #empezamos a medir cada punto con los centroides.
    for x in range(c):
        #creamos distancias, que almacenará las distancias entre el punto y los centroides.
        distancias=[]
        for i in range(num_cen):
            ele1=e_entrenamiento.iloc[x]
            ele2=centroides.iloc[i]
            distancia=mt.dist(ele1, ele2)
            distancias.append(distancia)
        #obtenemos el indice del menor numero de la lista distancias
        imd=distancias.index(min(distancias))
        grupos[imd].append(x)
    #RECUERDA RENOMBRRAR CENTROIDES.
    #calculamos los centroides
    for a in range(k):
        b=grupos[a]
        media=e_entrenamiento.iloc[b].mean().to_frame().T
        medias=pd.concat([medias, media])
    #print(medias)!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    #verificamos coincidencia
    tolerancia=[]
    for i in range(k):
        #tol es la diferencia de los centroides i actuales.
        tol=mt.dist(medias.iloc[i], centroides.iloc[i])
        tolerancia.append(tol)
    if any(x>0.001 for x in tolerancia):
        centroides=medias
    else:
        centroides=medias
        coincidencia=True
print(centroides)
#print(e_prueba)
#Hacemos la prueba con e_prueba
for x in range(len(e_prueba)):
    delta=[]
    for i in range(k):
        el1=e_prueba.iloc[x]
        el2=centroides.iloc[i]
        dist=mt.dist(el1, el2)
        delta.append(dist)
    ind_md=delta.index(min(delta))
    clases[ind_md].append(x)
#imprimir en que centroide queda cada valor
print(f"las clases son: {clases}")
matriz=[]
for h in range(k):
    print(f"En el centroide {h} quedaron los siguientes elementos") 
    clus=clases[h]
    sub=e_prueba.iloc[clus]
    print(sub)
    lista_index=sub.index.tolist()
    matriz.append(lista_index)
print(matriz)
#Efectividad
cefectividad=0
citeraciones=50
for lista in matriz:
    for i in lista:
        if i in range(citeraciones-50, citeraciones):
            cefectividad+=1
        else:
            pass
    citeraciones+=50
#sacamos porcentaje
porcentaje=(cefectividad/len(e_prueba))*100
print(f"El porcentaje de efectividad es: {porcentaje}%")