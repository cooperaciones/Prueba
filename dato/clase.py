# saludo.py
import sys

print(sys.argv)  # Muestra todos los argumentos
if len(sys.argv) > 1:
    variable = sys.argv[1]
    print(f'Hola {variable}')
else:
    print("Por favor, pasa tu nombre como argumento.")

