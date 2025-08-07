"""def funci1 (nombre):
    def funci2 ():
        print(" Hola como estas ")
        print(nombre)
        print("bai nn")
    return funci2
funci1("dario") """

"""from datetime import datetime

# Esta función obtiene la fecha actual
def obtener_fecha():
    return datetime.today().strftime("%d - %m - %Y")

# Esta función obtiene la hora actual
def obtener_hora():
    return datetime.now().strftime("%H:%M:%S")

# Esta función muestra la fecha y hora completas
def tod(fecha, hora):
    print(f"La fecha a la que nos encontramos es {fecha}, con hora {hora}")

# Llamada del programa principal
fecha_actual = obtener_fecha()
hora_actual = obtener_hora()
tod(fecha_actual, hora_actual)
"""
"""def hola1 ( hola2 ):
    def hola3 ():
        print("holaaa")
        hola2()
        print("ME voy cahp")
    return hola3

@hola1
def saludar ():
    print("DIPPER POR SIEMPRE")

@hola1
def despedice ():
    print("MABEL POR SIEMPRE")

saludar()
despedice()"""

def sumar_noc (*args,**kwargs):
    cc = 0
    for num in args:
        cc += num
    return cc


def operarpares(operacion):
    def wrapper (*args, **kwargs):
        SoloPares = list(filter(lambda num: num%2 ==0, args))

        resoltado = operacion(*SoloPares,**kwargs)
        print(f"El resultado de la operacion es : {resoltado}")
        return resoltado
    return wrapper
sumarpares = operarpares(sumar_noc)
sumarpares  (1,2,3,4,5,6)

@operarpares
def multiplicar (*args, **kwargs):
    cc2= 1
    for num in args:
        cc2 *= num
    return cc2
multiplicar(1,2,3,4,5,6,7,8)



@operarpares
def restar (*args,**kwargs):
    cc3 = 0
    for num in args:
        cc3 -= num
    return cc3

restar(22,21,20)