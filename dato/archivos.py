

"""with open ("ejemplo.txt" , "w") as archivo :
    archivo.write("Cadena de texto ")
    archivo.write("Mas Cadenas de textos ")
    archivo.write(" Quiero ir a mi casa ")
"""


"""
with open('ejemplo.txt', 'r') as archivo:
    contenido = archivo.read()
    print(contenido)"""


"""with open('ejemplo.txt', 'r') as archivo:
    linea = archivo.readline()
    while linea:
        print(linea, end='')  # El end='' evita que se agregue una nueva línea adicional
        linea = archivo.readline()"""



"""def leer_archivo ():
    try:
        archivo = open ( "ejemplo.txt" , "r",encoding="UTF-8")
    except FileNotFoundError : 
        print(" No existe ese archio") 
    except Exception as e :
        print(repr(e))
    else:
        lectura = archivo.readlines()
        return lectura
        


def main():
    lectura = leer_archivo()
    if not lectura :
        print("Fin del programa ")
        return
    for  indice, texto in enumerate(lectura,start=1):
        print(f"{indice} --{texto}",end="")

main ()"""

import json

datos = {
    "nombre": "Juan",
    "edad": 30,
    "ciudad": "Madrid"
}

{"dario" : "pepe",
 "edad" : 17,
 "pais": " Carnalto"}


with open('datos.json', 'w') as archivo:
    json.dump(datos, archivo)


# Leer archivo JSON
"""with open("datos.json", "r") as archivo:
    datos1 = json.load(archivo)
    for indice , date in enumerate(datos1):
        print (f"{indice} --{datos1}")

print(datos1)"""


cadena_json = json.dumps(datos)
print(cadena_json)