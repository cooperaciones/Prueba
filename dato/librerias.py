"""import math

import random

import datetime

import time

numero = float(input("Ingresa un número: "))
raiz = math.sqrt(numero)
print(f"La raíz cuadrada de {numero} es {raiz}")


numero = random.randint(1, 10)
print(f"Número aleatorio entre 1 y 10: {numero}")



hoy = datetime.datetime.now()
print(f"Fecha y hora actual: {hoy}")



print("Espérame 10 segundos...")
time.sleep(10)
print("¡Listo!")
"""
"""
import  math

x = float(input (" Ingresa tu numero"))
raiz = math.sqrt(x)
raiz_redondeada = round(raiz, 2)
print(raiz_redondeada)"""

"""import math

x = float(input (" Ingresa tu numero"))
potencia = math.pow(x,3)
potencia2 = round(potencia,3)
print(potencia2)"""

import random
ran = random.randint(1,5)
while True:
   
    x = int(input (" Ingresa tu numero : "))
    if x == ran :
        print("Adivinaste")
        break
    else:
        print("INtenta denuevo")


