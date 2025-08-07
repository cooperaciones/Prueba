"""class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre    # atributo
        self.edad = edad        # atributo

    def saludar(self):         # método
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")
# Crear un objeto
persona1 = Persona("Dario", 20)

# Llamar al método
persona1.saludar()


persona2 = Persona("Julio", 34)

# Llamar al método
persona2.saludar()


"""
"""class persona : 
    def __init__(self, nombre , edad):
        self.nombre =  nombre
        self.edad = edad
    def saludar (self):
        print(f"Hola como estas {self.nombre} tu edad es {self.edad}")

persona1 = persona("Dario", 17)

persona1.saludar()"""


"""class persona :
    def __init__(self, nombre , edad):
        self.nombre = nombre
        self.edad = edad
    def saludar (self):
        print (f"hola como estas {self.nombre}  veo que tu edad es {self.edad}")

persona1 = persona("Roke" , 11)
persona1.saludar()"""

"""class Transporte:
    def moverse(self):
        pass  # método genérico

class Bicicleta(Transporte):
    def moverse(self):
        print("La bicicleta se mueve pedaleando")

class Avion(Transporte):
    def moverse(self):
        print("El avión vuela por el cielo")

# Uso:
b = Bicicleta()
b.moverse()

a = Avion()
a.moverse()
  
"""
"""🔸 Ejercicio 1
Crea una clase Animal con un método hacer_sonido().
Luego crea las clases Perro y Vaca que hereden de Animal y personalicen ese método.

"""

"""class Animal ():
    def hacer_sonido(self):
        print("SOYYY FERROZZZZ")

class Perro (Animal):
    def hacer_sonido(self):
        print("wau wau")

class Vaca (Animal ):
    def hacer_sonido(self):
         print("muuuu muuu")

# Crear los objetos
perro1 = Perro()
vaca1 = Vaca()

# Llamar al método desde los objetos
perro1.hacer_sonido()
vaca1.hacer_sonido()
    
    """
"""
🔹 Ejercicio 1: Dispositivos electrónicos
Crea una clase Dispositivo con un método encender().
Luego crea las clases Celular y Laptop que hereden de Dispositivo 
y sobrescriban el método con un mensaje personalizado
    """
"""
class dispositivo ():
    def encender (self) : 
        print(" no me dejo poner el pass")

class celular (dispositivo):
    pass

class laptop ( dispositivo) :
    def  encender(self):
        print (" Apples")

celu = celular()
lap = laptop()

celu.encender()
lap.encender()
"""
"""
class Vehiculo:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color

    def detalles(self):
        print(f"Vehículo Marca: {self.marca} | Modelo: {self.modelo} | Color: {self.color}")

# Lista para almacenar los vehículos creados
vehiculos = []

# Menú interactivo
while True:
    print("\n=== MENÚ VEHÍCULOS ===")
    print("1. Agregar un vehículo")
    print("2. Ver todos los vehículos")
    print("3. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        marca = input("Marca del vehículo: ")
        modelo = input("Modelo del vehículo: ")
        color = input("Color del vehículo: ")
        nuevo_vehiculo = Vehiculo(marca, modelo, color)
        vehiculos.append(nuevo_vehiculo)
        print("Vehículo agregado exitosamente.")

    elif opcion == "2":
        print("\n=== Lista de Vehículos ===")
        if len(vehiculos) == 0:
            print("No hay vehículos registrados.")
        else:
            for i, v in enumerate(vehiculos):
                print(f"{i+1}. ", end="")
                v.detalles()

    elif opcion == "3":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida. Intenta nuevamente.")
 """


"""class Vehiculo:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color

    def detalles(self):
        print("Vehículo Marca:", self.marca, " Modelo:", self.modelo, " Color:", self.color)

vehiculo1 = Vehiculo('Toyota', 'Corolla', 'Rojo')
vehiculo2 = Vehiculo('Chevrolet', 'Captiva', 'Azul')
vehiculo3 = Vehiculo('Kia', 'Seltos', 'Verde')

vehiculo1.detalles()
"""

"""class CajeroAutomatico:
    def __init__(self, saldo):
        self.saldo = saldo

    def consultar_saldo(self):
        print(f"Tu saldo es: ${self.saldo}")

    def retirar_dinero(self, cantidad):
        if cantidad <= self.saldo:
            self.saldo -= cantidad
            print(f"Has retirado ${cantidad}. Nuevo saldo: ${self.saldo}")
        else:
            print("Fondos insuficientes")

# --- Uso del sistema ---
usuario = CajeroAutomatico(5000)
usuario.consultar_saldo()
usuario.retirar_dinero(1500)
usuario.consultar_saldo()
 """


"""class Paciente :
    def __init__ (self, nombre , edad , diagnostico) :
        self.nombre = nombre
        self.edad = edad
        self.diagnostico = diagnostico
    def resultado (self):
        print(f"Nombre : {self.nombre} . La edad del paciente es {self.edad}. Con un diagnostico de : {self.diagnostico}")
    

lista_pacientes = []

while True:
    print("Bienvenido al laboratorio de dario")
    print("                                                                                  ")
    print("1. Agregar Paciente")
    print("2. Ver Resultados")
    print("3. Salir ")

    option  = int(input("Elige tu opcion : "))
    
    if option == 1 :
        nombre = input (" Ingresa tu nombre : ")
        edad = input(" Ingresa tu edad : ")
        diagnostico = input ( " Cuentanos sobre tu problema :")

        totito = Paciente(nombre,edad,diagnostico)
        lista_pacientes.append (totito)
        print("                      ")
        print("Agregado exitosamente")

    elif option == 2 :
        print ("Has ingresado a la base de datos")
        if len(lista_pacientes) == 0: 
            print (" No se registran datos")
        else:
            for i, v in enumerate(lista_pacientes):
                print(f"{i+1}. ", end="")
                v.resultado()
    elif option == 3 :
        print(" Muchas gracias por usar el programa")
        break
    else :
        print(" Opcion invalida")

    
"""
"""
class Academia:
    def __init__(self, nombre, curso, promedio):
        self.nombre = nombre
        self.curso = curso
        self.promedio = promedio

    def mostrar(self):
        print(f"Nombre: {self.nombre}, Curso: {self.curso}, Promedio: {round(self.promedio, 2)}")


Estudiantes = []

while True:
    print("\n=== Bienvenido ===")
    print("1. Agregar estudiante")
    print("2. Ver estudiantes")
    print("3. Salir")

    option = int(input("Elige tu opción: "))

    if option == 1:
        nombre = input("Ingresa tu nombre: ")
        curso = input("Ingresa tu curso: ")
        print("Vas a ingresar tus 3 notas del periodo")
        nota1 = float(input("Nota 1: "))
        nota2 = float(input("Nota 2: "))
        nota3 = float(input("Nota 3: "))
        promedio = (nota1 + nota2 + nota3) / 3

        estudiante = Academia(nombre, curso, promedio)
        Estudiantes.append(estudiante)
        print("✅ Estudiante agregado exitosamente.")

    elif option == 2:
        print("\n📋 Base de datos de estudiantes:")
        if len(Estudiantes) == 0:
            print("⚠️ No se registran datos.")
        else:
            for i, v in enumerate(Estudiantes):
                print(f"{i + 1}. ", end="")
                v.mostrar()

    elif option == 3:
        print("👋 Gracias por usar el programa.")
        break
    else:
        print("❌ Opción inválida.")
"""

"""
class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.__saldo = saldo  # atributo privado

    def retirar(self, cantidad):
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f"Se retiraron ${cantidad}. Saldo restante: ${self.__saldo}")
        else:
            print("Cantidad inválida o saldo insuficiente.")

    def mostrar_saldo(self):
        print(f"Saldo actual de {self.titular}: ${self.__saldo}")

# Crear cuenta con nombre "Dario" y saldo 4000
cuenta = CuentaBancaria("Dario", 4000)

# Mostrar el saldo inicial
cuenta.mostrar_saldo()

# Retirar 500
cuenta.retirar(500)

# Mostrar el saldo luego del retiro
cuenta.mostrar_saldo()
"""
"""
🧩 Ejercicio para ti
🎯 Crea una clase llamada Estudiante con los siguientes requisitos:

Atributos privados: nombre, __nota1, __nota2, __nota3

Método promedio() que calcule el promedio de las 3 notas.

Método mostrar_info() que imprima el nombre y el promedio.

Agrega protección: si alguna nota es menor a 0 o mayor a 5, no se permite."""

"""class Estudiante:

    def __init__(self, nombre , n1 , n2 , n3 ):
        self.nombre  = nombre
        self.n1 = n1
        self.n2 = n2
        self.n3 = n3
    
    def promedio (self):
        total =  ( self.n1+self.n2+self.n3) / 3
        return total
    
    def Mostrar_info (self):
        prom = self.promedio()
        if 0 < prom <= 5 :
           print(f"El estudiante {self.nombre} tiene un promedio de {prom:.2f}")
        else:
            print(f"El promedio de {self.nombre} no es válido.")
    
Estu =  Estudiante("Dario" , 4,2,3)"""

"""class Estudiante:
    def __init__(self, nombre, n1, n2, n3):
        self.__nombre = nombre       # privado
        self.__n1 = n1               # privado
        self.__n2 = n2
        self.__n3 = n3

    def __promedio(self):            # método privado
        return (self.__n1 + self.__n2 + self.__n3) / 3

    def mostrar_info(self):         # método público (lo que ve el usuario)
        prom = self.__promedio()
        if 0 < prom <= 5:
            print(f"El estudiante {self.__nombre} tiene un promedio de {prom:.2f}")
        else:
            print(f"El promedio de {self.__nombre} no es válido.")
Estu =  Estudiante("Dario" , 4,2,3)
  
Estu.mostrar_info   ()

          """

"""class Animal:
    def sonido(self):
        print("Este animal hace un sonido")

class Perro(Animal):
    def sonido(self):
        print("El perro dice: ¡Guau!")

class Gato(Animal):
    def sonido(self):
        print("El gato dice: ¡Miau!")

# Polimorfismo en acción
animales = [Perro(), Gato(), Animal()]

for animal in animales:
    animal.sonido()  # Se comporta distinto según el tipo de objeto
"""

"""class Calculadora:
    def suma(self, a, b=0, c=0):
        return a + b + c

calc = Calculadora()

print(calc.suma(5))        # 5
print(calc.suma(5, 3))     # 8
print(calc.suma(5, 3, 2))  # 10
"""

"""
class Animal ():
    def hacer_sonido (self):
        print("Soy un animal")

class Perro(Animal):
    def hacer_sonido(self):
        print("wau")

class gato (Animal):
    def hacer_sonido(self):
        print("miau")

sonidos =[ Perro (), gato(), Animal()]
for  i in sonidos:
    i.hacer_sonido()"""


"""class Figura ():
    def area (self):
        print ( " Son figuras geometircas ")


class Cuadrado (Figura ):
    def __init__ (self,lado):
        self.lado = lado
        ladito = self.lado
        total1 = ladito*4
        print("soy un cuadrado jeje")

        return total1

class Triangulo (Figura):
    def __init__ (self,base,altura):
        basecita = self.base
        alturita = self.altura
        print("Sooy el triagulo")
        total2 = (alturita*basecita) / 2

"""
"""
class Figura:
    def area(self):
        print("Son figuras geométricas genéricas.")

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado
    
    def area(self):
        total = self.lado ** 2
        print(f"Soy un cuadrado. Área = {total}")

class Triangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    
    def area(self):
        total = (self.base * self.altura) / 2
        print(f"Soy un triángulo. Área = {total}")

# Polimorfismo
figuras = [Cuadrado(4), Triangulo(3, 6), Figura()]

for figura in figuras:
    figura.area()"""

import math

class Figura3D:
    def volumen(self):
        print("Estas son figuras 3D.")

class Cubo(Figura3D):
    def __init__(self, lado):
        self.lado = lado

    def volumen(self):
        volumen_cubo = self.lado ** 3
        print(f"El volumen del cubo es: {volumen_cubo:.2f}")

class Esfera(Figura3D):
    def __init__(self, radio):
        self.radio = radio

    def volumen(self):
        volumen_esfera = (4 / 3) * math.pi * (self.radio ** 3)
        print(f"El volumen de la esfera es: {volumen_esfera:.2f}")

# Lista de figuras
figuras = [Cubo(5), Esfera(3), Figura3D()]
for figu in figuras:
    figu.volumen()





