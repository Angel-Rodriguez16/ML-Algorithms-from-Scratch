import pandas as pd
#Verificar que esté bien tomar n_car para crear nuevas_caracteristicas
bandera=True
while bandera==True:
    try:
        #Se pide el nombre del archivo y caracteristicas ya que será un programa general
        archivo=input("introduce el nombre del archivo: ")
        caracteristicas=input("introduce una lista con los nombres de las caracteristicas \n que usarás: ")
        clase=input("introduce el nombre del atributo que es la clase: ")
        clase=clase.split(',')
        caracteristicas=caracteristicas.split(",")
        elementos1 = pd.read_csv(archivo)
        elementos = elementos1[caracteristicas]
        clases = elementos1[clase]
        bandera=False
    #Validaciones
    except FileNotFoundError:
        print("Este archivo no se encuentra, vuelve a intentarlo.Debes escribir exactamente el nombre del archivo: ")
    except ValueError:
        print("Introduciste mal en nombre de las caracteristicas o la clase")
    except KeyError:
        print("Posiblemente ingresaste un numero en vez del nombre")
c=len(elementos)
#introducimos el numero de etiquetas y validamos
b1=True
while b1 == True:
    try:
        num_etiq=int(input("Cuantas etiquetas quieres generar: "))
        if num_etiq not in range(c):
            print("El valor debe estar entre 1 y el numero de elementos")
        else:
            b1=False
    except ValueError:
        print("Tiene que ser numero entero")
#Obtenemos el nuevo valor para las caracteristicas.
errores_lista=[]
repet=[]
for i in caracteristicas:
    discretizacion=pd.cut(elementos[i], bins=num_etiq, include_lowest=True)
    #n_car contiene los valores de la columna correspondiente actualizados con las nuevas caracterisiticas
    n_car=discretizacion.cat.codes
    #Vamos a ver el error de cada caracteristica.
    repetidos=[]
    #Aqui vimos cada caracteristica y sus indices
    errores=0
    mas_rep=[]
    for x in n_car:
        if x not in repetidos:
            #Sacamos los indices donde se encuentra la caracteristica x
            ind=n_car[n_car == x].index.tolist()
            repetidos.append(x)
            #Sacamos la clase de los valores respectivos donde se encuentra la caracteristica x
            clase_car=clases.iloc[ind]
            #con .mode() elegimos el mas repetido en clase_car
            e=clase_car.mode()
            e2=e[clase].values[0][0]
            c1=0
            mas_rep.append(e2)
            #Ahora sacamos el error
            #print(f"el atributo {i} la caracteristica {x} la clase es: {e2}")
            for n in clase_car[clase].values:
                if n == e2:
                    c1+=1
            err=len(clase_car) - c1
            errores+=err
    #Aqui agregamos a la lista de listas la clase de las caracteristicas del atributo
    repet.append(mas_rep)
    #errores_lista contiene el numero de errores de cada atributo
    errores_lista.append(errores)
#print(f"Los errores son {errores_lista}")
#elegimos el atributo con menor numero de errores y tomamos el indice
resultado=errores_lista.index(min(errores_lista))
#imprimimos la respuesta
print(f"La regla es: {caracteristicas[resultado]}")
#Creamos una lista con los valores de las nuevas caracteristicas con ayuda de n_car (El cual contenia la columna con las caracteristicas actualizadas)
nuevas_caracteristicas=[]
for h in n_car:
    if h not in nuevas_caracteristicas:
        nuevas_caracteristicas.append(h)
    else:
        pass
c2=0
for j in nuevas_caracteristicas:
   print(f"Para la caracteristica {j} la clase es {repet[resultado][c2]}")
   c2+=1