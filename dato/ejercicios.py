#🔹 Ejercicio 1: Conversor de edad a meses
"""(Usa variables, tipos de datos, operadores aritméticos)
Pide al usuario su edad en años y muestra cuántos meses ha vivido aproximadame"""

"""años = int(input("Ingresa tu edad: "))
meses = 12
total = años * meses
print (f"Tu edad en meses son {total} meses")
"""


#🔹 Ejercicio 2: Comparador de números
"""(Usa input(), conversión de tipos y condicionales)
Solicita dos números al usuario.
Imprime cuál es el mayor, o si son iguales.
"""

"""nu1 = int(input("Ingresa un numero : "))
nu2= int(input("Ingresa un numero : "))

if nu1 > nu2 :
    print (f"El numero {nu1} es mayor que {nu2} ")
elif nu1 == nu2:
    print(" Los numeros son iguales")
else:
    print (f"{ nu2 } es mayor que {nu1}")"""



#🔹 Ejercicio 3: Calculadora de área de rectángulo
"""(Usa variables, input(), operadores, print() y tipos de datos)
Pide al usuario la base y la altura de un rectángulo.
Calcula e imprime su área.
"""
"""base = int(input("Ingresa la base del rectangulo : "))
altura = int(input("Ingresa la altura del rectangulo : "))

area = base * altura

print (f"El area del rectangulo es { area }")"""

#🔹 Ejercicio 4: Adivina el número
"""(Usa if, elif, else)
Define una variable numero_secreto con un número fijo (por ejemplo, 7).
Pide al usuario que lo adivine.
Imprime si acertó, si es muy alto, o si es muy bajo."""


"""
numero_secreto = 4
nue = int(input("Ingresa un número: "))

if nue == numero_secreto:
    print("¡Este es el número!")
elif nue > numero_secreto:
    print("Muy alto")
else:
    print("Muy bajo")
"""

#🔹 Ejercicio 5: Contador del 1 al 10
"""(Usa un for con range() y print())
Imprime los números del 1 al 10 uno por uno."""

"""for i in range (1,11) :
    print (i)"""

# 🔹 Ejercicio 2.1 — División exacta y módulo
"""Pide dos números al usuario e imprime:

El resultado de la división entera (//)

El residuo de la división (%)"""

"""nu1 = int(input (" Ingresa un numero : "))
nu2 = int(input (" Ingresa un numero : "))

total1 = nu1 // nu2
total2 = nu1 % nu2

print (f" El resultado de la division { total1}")
print (f" El residuo de la divisio {total2} ")"""

#🔹 Ejercicio 2.2 — Potencias
"""Pide al usuario una base y un exponente.
Muestra el resultado de elevar la base al exponente usando **.
"""
"""print (" Vamos a calcular el exponente de una base  ")

base  = int(input("Ingresa la base "))
expone  = int(input("Ingresa el exponente"))
toto = base ** expone

print (f" La base {base} elevada con el exponente {expone} =  {toto} ")"""

#🔹 Ejercicio 2.3 — Aprobado con condiciones lógicas
"""Pide al usuario dos notas (0 a 5).
El estudiante aprueba si ambas son mayores o iguales a 3.0.
Muestra un mensaje según el caso.
(Usa operador and)
"""

"""nut1 = int(input (" Ingresa tu nota 1  : "))
nut2 = int(input (" Ingresa tu nota 2 : "))

if nut1 >= 3    and nut2 >= 3 :
    print ("Apruebas el curso")
else :
    print("Estas reprobado ")"""

#🔹 Ejercicio 3.1 — Edad válida
"""Pide la edad de una persona.
Si tiene entre 18 y 65 años (inclusive), muestra "Edad válida para trabajar".
(Usa and) """

"""edad  = int( input ("Ingresa tu edad "))

if edad >= 18 and edad <= 65 :
    print ("Edad para trabajar")
else :
    print(" no puedes trabajar")"""

#Pide una contraseña.
"""Si la contraseña es "python123" o "admin2025", da acceso.
Sino, deniega el acceso.
(Usa or) """

"""contraseña = "python123"
contraseña2 = "admin2025"

cin = input("Ingresa tu contraseña : ")


if cin == contraseña or cin ==  contraseña2 :
    print (" Acceso consedido ")
else:
    print(" Acceso denegado ")"""

#🔹 Ejercicio 3.3 — Número fuera de rango
"""Pide un número del 1 al 10.
Si el número no está en ese rango, muestra "Número inválido".
(Usa not)

 """
"""for ra in range (1,11):
    pu = int(input("ingresa  un numero "))
    if pu > ra :
        print (" Te pasaste el limite")

    else :
        print(" Estas en el rago")
        break"""

"""🔹 Ejercicio 1: Usuario mayor y con acceso
Pide al usuario su edad y si tiene una tarjeta de acceso (escribe "sí" o "no").
Solo puede entrar si es mayor o igual a 18 años y tiene tarjeta.

💡 Usa and"""

"""edad = int(input(" Ingresa tu edad : "))

print(" Tienes Tarjeta? : " \
"1. SI" \
"2. NO ")

tark = int (input (" Ingresa tu opcion =  "))

if edad >= 18 and tark == 1 : 
    print (" Puedes acceder")
else :
    print ( " No cumples los requisitos  ")
"""


"""🔹 Ejercicio 2: Beca por notas o situación
Pide dos datos al usuario:

Nota final (entre 0 y 5)

Situación especial (sí/no)

Si tiene una nota mayor o igual a 4.5 o está en situación especial, le dan beca.

💡 Usa or


"""
"""
nota = float (input("Ingresa tu nota : "))

print("Presentas una situacion especial ?")
print("1. Si")
print("2. No")
situ = int(input("Elige tu opcion =  "))
if nota >= 4.5 or situ == 1 :
    print("Eres beneficiario de la beca")

else:
    print (" no cumples los requisitos ")"""


"""Pide una contraseña al usuario.
Debe mostrar “Válida” solo si:

Tiene al menos 8 caracteres

Y no contiene espacios

💡 Usa and y not """
"""cotra = input("Ingresa tu contraseña: ").strip()


# Validamos la contraseña
if len(cotra) >= 8 and " " not in cotra:
    print("Contraseña válida")
else:
    print("Contraseña inválida")
"""

"""🔹 Ejercicio 4: Número fuera de 1 a 100
Pide un número.
Debe mostrar “Fuera de rango” solo si no está entre 1 y 100 (inclusive).

💡 Usa not
"""
"""nun = int(input("Ingresa un número: "))

if not (1 <= nun <= 100):
    print("Fuera de rango")
else:
    print("Dentro de rango")
"""

"""🔹 Ejercicio 5: Edad y nivel educativo
Pide dos datos:

Edad

Nivel educativo (escribe "primaria", "secundaria", "universidad")

Si la edad es mayor a 22 y el nivel es “universidad”, mostrar “Adulto universitario”.
En cualquier otro caso, mostrar “Otro grupo”.

💡 Usa and, !=, y condicionales combinados"""

"""edad = int(input(" Ingresa tu edad :"))
print ("Ingresa tu nivel educativo ")
print("1. Primaria")
print("2. Secundaria")
print("3. Universidad")
estado = int(input("Elige una opccion "))
if edad >= 22 and estado == 3 :
    print (" Adulto Universitario")
else :
    print (" Otro grupo ")"""

"""frutas = ["manzana", "pera", "uva"]
for fruta in frutas:
    print(fruta)
"""


# SEGUNDO DIA / RACHA


"""🔸 Ejercicio 1: Contador del 1 al 10
Usa un bucle for para imprimir del 1 al 10. """

"""for n in range(1,11):
    print (n)"""

"""🔸 Ejercicio 2: Contador con while
Haz lo mismo que arriba, pero con un while.
"""
"""contador = 1
while contador <= 5:
    print(contador)
    contador += 1
 """


"""contad = 1
while contad <= 10:
    print (contad)
    contad += 1
"""
"""🔸 Ejercicio 3: Adivina el número secreto
Usa while

El usuario debe adivinar un número (por ejemplo, el 7)

Repite hasta que lo adivine

Usa break """

"""numero_secrec = 9 
while True : 

    numero = int(input("Ingresa tu numero adivinar : "))
    if numero == numero_secrec :
        print (" Adivinaste el numero")
        break

    else:
        print("numero equivocado")"""


"""🔸 Ejercicio 4: Números pares del 1 al 20
Usa un for

Imprime solo los pares usando continue

 """

"""for u in range(2,21,2):
    print (f"Numeros pares {u}")
    continue
"""
"""🔸 Ejercicio 5: Menú interactivo (bucle infinito con while)
Muestra un menú con 3 opciones y una opción "salir"

Mientras no elija "salir", debe seguir mostrando el menú

"""

"""while True :
    print ("1 .Inicio")
    print ("2 .Opciones ")
    print ("3 .Salir")
    nume = int(input("Ingresa tu opccion : "))

    if  not nume  == 3 : 
        print ("Ingresa denevo ")
    else :
        print ( " Muchas gracias ")
        break
    """


"""🔸 Ejercicio 1: Suma de los primeros N números
Pedir al usuario un número N y calcular la suma de todos los números del 1 al N usando un bucle. """

"""n = int(input("Ingresa un número: "))
suma = 0
for i in range ( 1 , n +1):
    suma += i

print (f"Tu resultado es  {suma }")"""

"""🔸 Ejercicio 2: Contador de pares e impares
Pedir al usuario 10 números. Usar un bucle para:

contar cuántos son pares

cuántos son impares

imprimir ambos resultados al final

 """
"""pares = 0
impares = 0

print("=== Ingresa 10 números ===")

for i in range(10):
    numero = int(input(f"Ingreso {i+1}/10: "))
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"Total de números pares: {pares}")
print(f"Total de números impares: {impares}")"""


"""🎯 Ejercicio: Contar positivos, negativos y ceros
🟢 Pedir al usuario que ingrese 10 números
✅ Contar cuántos son:

Positivos

Negativos

Ceros """
"""positivo = 0 
negativos = 0
ceros = 0 
print (" === Ingresa 10 numeros ===")
for nume in range (10):
    num = int(input(f"Ingreso {nume + 1} / 10 :  "))
    if num >= 1 :
        positivo +=1
    elif num < 0 :
        negativos += 1
    else:
        num == 0 
        ceros += 1
    
print( F"Numero de positivos {positivo}")
print( F"Numero de negativos {negativos}")
print( F"Numero de ceros {ceros}")"""

"""🔸 Ejercicio 2: Contador de pares e impares
Pedir al usuario 10 números. Usar un bucle para:

contar cuántos son pares

cuántos son impares

imprimir ambos resultados al final"""

"""pares = 0 
impares = 0

for i in range(10):
    numero = int(input(f"Datos Ingresados {i+1}/10 : "))
    if numero % 2 == 0 : 
        pares += 1
    else :
        impares += 1
print (f"Numero par { pares}")
print (f"Numero impares { impares }")"""



"""🔸 Ejercicio 3: Validar contraseña (máx 3 intentos)
Crear un programa que:

Tenga una contraseña correcta predefinida (admin123)

Le dé al usuario 3 intentos como máximo para adivinarla

Si acierta, mostrar “Acceso concedido”

Si falla las 3 veces, mostrar “Acceso bloqueado”

💡 Usar while + contador + break

 """

"""contador = 3
contraseña = "admin123"

while contador > 0:
    persona = input("Ingrese contraseña: ")

    if persona == contraseña:
        print("✅ Acceso concedido")
        break
    else:
        contador -= 1
        print(f"❌ Contraseña incorrecta. Te quedan {contador} intento(s).")

        if contador == 0:
            print("🔒 Acceso bloqueado. Demasiados intentos.")

   """

"""🔐 Ejercicio nuevo: PIN de cajero automático (3 intentos)
✅ Simular un cajero que pide al usuario un PIN de 4 dígitos (ej: 4321)
✅ Tiene 3 intentos como máximo para ingresarlo
🔁 Si se equivoca, mostrar cuántos intentos quedan
🔒 Si falla las 3 veces: mostrar "Tarjeta bloqueada"
✅ Si acierta: mostrar "Bienvenido al sistema"""


"""contra = 1234
contador = 3
print("Bienvenido , Ingresa tu contraseña ")
while contador > 0:
    persona = int(input("Contraseña :  "))
    if persona == contra :
        print("Acceso conseido")
        break
    else:
        contador -= 1
        print("Contraseña incorrecta")
        print(f"Te quedan {contador} oportunidades ")
        
    if contador == 0 :
        print ("Acceso Bloqueado ")"""

"""🔸 Ejercicio 4: Tabla de multiplicar personalizada
Pedir al usuario un número del 1 al 10 y mostrar su tabla de multiplicar hasta el 12."""


"""numero = int(input("Ingresa un número del 1 al 10: "))

print(f"📋 Tabla de multiplicar del {numero}:")

for i in range(1, 13):  # del 1 al 12
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
"""


"""🎯 Enunciado:
✅ Pedir al usuario un número del 1 al 10
🔁 Mostrar los primeros 10 múltiplos de ese número
Ejemplo: si el usuario elige 3, el programa muestra: """

"""numero = int (input("Ingresa un numero de 1 al 10 : "))
for i in range(1,11):
    resultado = numero * i
    print(f"El resultado de {numero} x { i } es {resultado}")"""


"""🔸 Ejercicio 5: Menú con acumulador de suma
Crear un menú con opciones:


Copiar
Editar
1. Ingresar número
2. Ver suma total
3. Salir
Mientras elija la opción 1, que pida un número y lo sume al total

Con la opción 2, mostrar cuánto va la suma

Opción 3 sale del programa """

"""total = 0 
while True :
    print(" === Bienvenido  al menu === ")
    print("1. Ingresar numero a sumar")
    print("2. Ver total de suma")
    print("3. Salir")
    pcion = int(input("Elige una opcioin : "))
    if pcion == 1 :
        numero = int(input("Numero : "))
        total = total + numero
        print("Numero agregado")
    elif pcion == 2:
        print(f"El resultado de tu suma es {total}")
    
    else:
        pcion == 3
        print("Muchas gracias ")
        break"""
    
