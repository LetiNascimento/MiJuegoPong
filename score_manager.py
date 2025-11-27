
""" Archivo creado para guardar y leer los puntajes del juego.
    Permite mantener un historial de puntajes en un archivo de texto simple."""



import os

# ARCHIVO DE SCORES
SCORE_FILE = "scores.txt"

# si no existe el archivo, lo creamos vacio para evitar errores al leerlo
if not os.path.exists(SCORE_FILE):
    with open(SCORE_FILE, "w") as f:
        pass # solo se crea el archivo, sin contenido


# FUNCIONES

""" Def guardar_score() agrega un nuevo puntaje al archivo, cada línea tiene el formato: nombre, puntaje"""

def guardar_score(nombre, puntaje):
    with open(SCORE_FILE, "a") as f:
        f.write(f"{nombre},{puntaje} \n")

""" Def leer_scores() lee todos los puntajes guardados y devuelve una lista de tuplas 
ordenadas del mayor al menor puntaje.
"""
def leer_scores():
    scores = []

    with open(SCORE_FILE, "r") as f:
        for linea in f:
            linea = linea.strip() # elimino espacios y saltos de línea

            if "," not in linea: # ignoro líneas mal formateadas
                continue

            nombre, valor = linea.split(",")

            try:
                valor = int(valor) # convierto puntaje a entero
            except:
                continue

            scores.append((nombre,valor))
    # ordeno la lista de mayor a menor según el puntaje
    
    scores.sort(key=lambda x: x[1], reverse= True)
    # x[1] indica que se ordena por la segunda parte de la tupla, el puntaje
    # reverse = True asegura que el puntaje más alto quede primero
    return scores

def limpiar_scores():
    """ def lipiar_score() borra todo el contenido del archivo scores.txt,
    reiniciando los puntajes."""
    with open(SCORE_FILE, "w") as f:
        f.write("") # sobrescribe con vacío