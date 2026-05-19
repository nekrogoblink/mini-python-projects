import random

from random import randint

print ('--- Generador de ID único ---')

nombre = input('Ingrese su nombre: ')
apellido = input('Ingrese su apellido: ')
anio_nacimiento = input('Ingrese su año de nacimiento: ')

#Normalización de valores
nombre_normalizado = nombre.strip().upper()[0:2]
apellido_normalizado = apellido.strip().upper()[0:2]
anio_normalizado = anio_nacimiento.strip().upper()[2:3]

#Generar los valores aleatorios
aleatorio = randint(1000, 9999)

#Generar el valor de ID único

id_unico = f'{nombre_normalizado}{apellido_normalizado}{anio_normalizado}{aleatorio}'

print(f'''\nHola {nombre},
      Tu nuevo número de identificación (ID) generado es:
                     {id_unico}''')