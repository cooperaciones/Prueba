import sqlite3 as sql

# Crear base de datos (opcional, solo si no existe)
def crearBD():
    conn = sql.connect("Base_datos.db")
    conn.commit()
    conn.close()

# Crear tabla si no existe
def createTable():
    conn = sql.connect("Base_datos.db")
    cursor = conn.cursor()
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS Datos (
            name TEXT,
            folowers INTEGER,
            subs INTEGER
        )"""
    )
    conn.commit()
    conn.close()

# Insertar UNA sola fila
def insertRow(nombre, followers, subs):
    conn = sql.connect("Base_datos.db")
    cursor = conn.cursor()
    instruccion = "INSERT INTO Datos VALUES (?, ?, ?)"
    cursor.execute(instruccion, (nombre, followers, subs))
    conn.commit()
    conn.close()

# Insertar VARIAS filas a la vez
def insertRows(lista_datos):
    conn = sql.connect("Base_datos.db")
    cursor = conn.cursor()
    instruccion = "INSERT INTO Datos VALUES (?, ?, ?)"
    cursor.executemany(instruccion, lista_datos)
    conn.commit()
    conn.close()

# Leer e imprimir todas las filas
def readRows():
    conn = sql.connect("Base_datos.db")
    cursor = conn.cursor()
    instruccion = "SELECT * FROM Datos"
    cursor.execute(instruccion)
    datos = cursor.fetchall()
    conn.close()
    for fila in datos:
        print(fila)

# ----------------------------
# BLOQUE PRINCIPAL
if __name__ == "__main__":
    # Solo necesitas estas dos líneas una vez (comenta después de usarlas):
    #crearBD()
    #createTable()

    # Insertar una sola fila (opcional)
    insertRow("Ibai", 700000, 25000)

    # Insertar varias filas
    streamers = [
        ("ElXokas", 1000000, 9500),
        ("Cristinini", 300000, 5500),
        ("Auronplay", 800000, 20000),
        ("Dario", 1, 0),
        ("Pepito", 1234, 567)
    ]
    insertRows(streamers)

    # Leer todos los datos
    readRows()
]]]