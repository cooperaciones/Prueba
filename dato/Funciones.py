"""def saludar():
    print("Hola, bienvenido Dario")
saludar()"""

"""def saludar_persona(nombre):
    print(f"Hola {nombre}, ¿cómo estás?")

saludar_persona("Dario")
saludar_persona("Juliio")"""

"""def sumar(a, b):
    return a + b

resultado = sumar(3, 5)
print(resultado)
 """

"""def area_triangulo(base, altura):
    return (base * altura) / 2
res = area_triangulo(8,5)
print(res)
"""
# ejerciocios segundo dia 
"""🔸 Ejercicio 1:
Crear una función llamada bienvenida() que imprima:

"Bienvenido al sistema, Dario"
Llamarla 3 veces."""


"""def bienvenida():
    print("Bienvenido al sistema , Dario")

bienvenida()
bienvenida()
bienvenida()
"""
"""
🔸 Ejercicio 2:
Crear una función multiplicar_por_10(numero) que reciba un número y retorne ese número multiplicado por 10. """
"""
def munti (nun):
    return nun * 10 
resultado = munti(8)
print(resultado)
"""

"""🔸 Ejercicio 3:
Crear una función es_par(numero) que retorne True si el número es par, y False si es impar.

 """

"""def numero_par (num1):
    if num1 % 2 == 0:
        print(f" El numero {num1} es par")
    else:
        print (f"El numero {num1} es impar")
res1 = numero_par(5)
res2 = numero_par(6)

res3 = numero_par(2)"""

"""def numero_par(num1):
    if num1 % 2 == 0:
        return True
    else:
        return False

# Y luego:
print(numero_par(5))  # False
print(numero_par(6))  # True
 """


"""🔸 Ejercicio 4:
Crear una función promedio(n1, n2, n3) que reciba 3 notas y retorne el promedio.

"""

"""def promedio (n1,n2,n3):
    return (n1 + n2 + n3) / 3

resul = promedio (3,3,3)
print(resul)"""


"""
def menu():
    while True:
        print("\n=== Bienvenido al menú ===")
        print("1. Saludar")
        print("2. Sumar 2 números")
        print("3. Salir")

        opcion = int(input("Ingresa tu opción: "))

        if opcion == 1:
            nombre = input("¿A quién quieres saludar? ")
            print(f"Hola, ¿cómo estás {nombre}?")

        elif opcion == 2:
            n1 = int(input("Ingresa el primer número: "))
            n2 = int(input("Ingresa el segundo número: "))
            print(f"La suma de {n1} + {n2} es {n1 + n2}")

        elif opcion == 3:
            print("Gracias por usar el sistema.")
            break

        else:
            print("Opción inválida, intenta otra vez.")
menu()"""

"""🔸 Ejercicio 1: Sistema de promedio con evaluación
Crea una función que reciba el nombre de un estudiante y tres notas.
Debe calcular el promedio y decir si:

Mayor o igual a 4.0: Aprobado con excelencia

Entre 3.0 y 3.9: Aprobado

Menor a 3.0: Reprobado """

"""def aprobador ():
    print(" === Bienvenido ===")
    nombre = input("ingresa tu nombre : ")
    nota1 = float(input("Ingresa tu nota 1 : "))
    nota2 = float(input("Ingresa tu nota 2 : "))
    nota3 = float(input("Ingresa tu nota 3 : "))
    print("El sistema esta analizando tus notas... ")
    promedio = (nota1 + nota2 + nota3 ) / 3
    if promedio >= 4.0 :
        print(f"El estudiante {nombre} / Aprobado con excelencia")
    elif promedio >= 3.0 and promedio <= 3.9 :
        print(f"El estudiante {nombre} / Aprobo " )
    else:
        promedio < 3.0 
        print(f"El estudiante {nombre} / Reprobo")

aprobador()
    
"""


"""🔸 Ejercicio 2: Conversor de temperatura con menú
Haz un programa con un menú que permita:

1. Convertir de Celsius a Fahrenheit
2. Convertir de Fahrenheit a Celsius
3. Salir
Usa funciones para cada conversión.
Fórmulas:

C → F: (°C × 9/5) + 32

F → C: (°F − 32) × 5/9 """

"""def menu ():
    while True :
        print(" === Bienvenido ===")
        print("1. Convertir de Celsius a Fahrenheit")
        print("2. Convertir de Fahrenheit a Celsius")
        print("3. Salir")
        opccion = int ( input ("Ingresa tu operacion a realizar : "))
        if opccion == 1 :
            nu1 = int(input("Ingresa tu dato Celsius : "))
            print("Este se convertira a Fahrenheit ")
            resultado1 = (nu1 * 9/5) + 32
            print(f"{nu1} Celsius  A Fahrenheit = {resultado1 }")
        elif opccion == 2 :
            nu2 = int(input("Ingresa tu dato Fahrenheit : "))
            print("Este se convertira a Celsius ")
            resultado2 = (nu2 - 32) * 5/9
            print(f"{nu2} Fahrenheit  A Celsius = {resultado2 }")
        elif opccion == 3:
            print("Muchas gracias por usar el programa :) ")
            break
        else:
            print("Opccion invalida ")

        
menu()"""



"""
🔸 Ejercicio 3: Contador de vocales
Crea una función que reciba una frase y cuente cuántas vocales tiene.
Debe ignorar mayúsculas y acentos.

Ejemplo:
Entrada: "Hola Dario, cómo estás"
Salida: Número de vocales: 8"""

"""def contar_vocales():
    print("=== Contador de vocales ===")
    frase = input("Ingresa tu frase: ").lower()
    contador = 0

    for letra in frase:
        if letra in "aeiou":
            contador += 1

    print(f"Total de vocales en la frase: {contador}")

contar_vocales()

    """

"""def contador ():
    contador_A = 0
    contador_E = 0
    contador_I = 0
    contador_O = 0
    contador_U = 0

    persona = int("Ingresa tu frace : ")
    vocal = int("Que vocal deseas contar : ")
    for v in vocal :
        if v in "a" :
            contador_A += 1
            print(f"Se encontraron {contador_A} a ")
        if v in "e" :
            contador_E += 1
            print(f"Se encontraron {contador_E} e ")
        if v in "i" :
            contador_I += 1
            print(f"Se encontraron {contador_I} i ")
        if v in "o" :
            contador_O += 1
            print(f"Se encontraron {contador_O} o ")
        if v in "u" :
            contador_U += 1
            print(f"Se encontraron {contador_U} u ")

contador()    """
"""
def contar_letra():
    frase = input("Ingresa tu frase: ").lower()
    letra_buscada = input("¿Qué letra deseas contar? ").lower()
    contador = 0

    for letra in frase:
        if letra == letra_buscada:
            contador += 1

    print(f"La letra '{letra_buscada}' aparece {contador} veces en la frase.")

contar_letra()
"""

def Menu():
    base_nombre = []
    base_contra = []
    
    while True:
        print("\n=== Bienvenido al sistema ===")
        print("1. Registrar Usuario")
        print("2. Iniciar Sesión")
        print("3. Salir")

        try:
            Eleccion = int(input("Tu opción: "))
        except ValueError:
            print("Por favor, ingresa un número válido.")
            continue

        if Eleccion == 1:
            nombrecto = input("Ingresa tu usuario: ")
            if nombrecto in base_nombre:
                print("Este usuario ya está registrado.")
                continue
            contraseña = input("Ingresa la contraseña: ")
            base_nombre.append(nombrecto)
            base_contra.append(contraseña)
            print("Registro exitoso.")

        elif Eleccion == 2:
            usuario = input("Ingresa tu usuario: ")
            contraseña = input("Ingresa tu contraseña: ")

            if usuario in base_nombre:
                posicion = base_nombre.index(usuario)
                if base_contra[posicion] == contraseña:
                    print("✅ Acceso concedido. Bienvenido al sistema.")
                else:
                    print("❌ Contraseña incorrecta.")
            else:
                print("❌ Usuario no registrado.")

        elif Eleccion == 3:
            print("Gracias por usar el sistema. ¡Hasta luego!")
            break

        else:
            print("Opción no válida. Intenta nuevamente.")
