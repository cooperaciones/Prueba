import json
datos = [
    {
        "nombre": "Leónidas",
        "edad": 30,
        "ciudad": "Santiago, Chile",
        "ocupacion": "Analista de Sistemas",
        "activo": False
    },
    {
        "nombre": "Ricardo",
        "edad": 25,
        "ciudad": "Mendoza, Argentina",
        "ocupacion": "Programador Python",
        "activo": True
    }
]

def escribir_json (datos ):
    try:
        with open("datos.json", "w") as archivo:
            json.dump(datos,archivo,indent=4)
    except Exception as e :
        print(" Error al escribir datos en el archivo:  " , repr(e) )

def leer_json ():
    try:
        with open("datos.json", "r") as archivo:
            datos_JSON = json.load(archivo)
    except FileNotFoundError:
        print(" NO se encontro el archivo")
    else:
        return datos_JSON



def main():
    escribir_json(datos)
    lectura_json = leer_json()
    if not leer_json:
        return
    print(lectura_json)
    """ for dato in lectura_json:
        print(dato)"""
main()