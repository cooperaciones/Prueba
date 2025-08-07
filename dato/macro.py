import keyboard
import time

# Este bucle presiona la tecla 'l' cada 0.1 segundos
while True:
    keyboard.press('l')
    time.sleep(0.1)
    keyboard.release('l')

"""import keyboardlllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllllll
import time

print("Macro iniciada: se recargará la página cada 15 segundos.")
print("Presiona 'Esc' para detenerla.")

time.sleep(3)  # Tiempo inicial para que puedas cambiar de ventana

try:
    while True:
        # Presiona Ctrl + R para recargar
        keyboard.press('ctrl')
        keyboard.press('r')
        time.sleep(0.1)
        keyboard.release('r')
        keyboard.release('ctrl')

        print("Página recargada.")

        # Espera 15 segundos antes de recargar otra vez
        for i in range(15):
            time.sleep(1)
            if keyboard.is_pressed('esc'):
                print("Macro detenida por el usuario.")
                raise KeyboardInterrupt

except KeyboardInterrupt:
    print("Programa finalizado.")
"""