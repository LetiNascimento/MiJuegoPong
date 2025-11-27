""" Archivo creado para la carga de recursos del juego:
imagenes, sonidos y fuentes.
Este archivo permite mantener el código limpio"""

import pygame
import constantes
import os

# DIRECTORIOS BASE

# ruta base donde esta este archivo
BASE_DIR = os.path.dirname(__file__)
# carpetas de recursos dentro del proyecto
IMG_DIR = os.path.join(BASE_DIR, "imagenes")
SND_DIR = os.path.join(BASE_DIR, "sonidos")
FONT_PATH = os.path.join(BASE_DIR, "PressStart2P-Regular.ttf")

# inicialización del mixer para poder reproducir sonidos
pygame.mixer.init()

# CARGA DE IMÁGENES:

# imagen de la pelota (se escala al tamaño definido en constantes)
# uso os.path.join en lugar de usar los separadores pues no lograba encontrar los archivos necesarios en sus carpetas
pelota_img = pygame.image.load(os.path.join(IMG_DIR, "pelota2.png"))
pelota_img = pygame.transform.scale(
    pelota_img,
    (constantes.PELOTA_TAMANO, constantes.PELOTA_TAMANO)
)
 # imagen fondo de la pantalla del juego

fondo_juego = pygame.image.load(os.path.join(IMG_DIR, "fondo.png"))
fondo_juego = pygame.transform.scale(
    fondo_juego,
    (constantes.ANCHO, constantes.ALTO)
)

# CARGA DE LOS SONIDOS:

sonido_golpe = pygame.mixer.Sound(os.path.join(SND_DIR, "tap_ball_pong.wav"))
sonido_score = pygame.mixer.Sound(os.path.join(SND_DIR, "score.wav"))

# Música que reproduce en el menú y la partida
pygame.mixer.music.load(os.path.join(SND_DIR, "fondogame.mp3"))

# CARGA DE FUENTES (se cargan bajo demanda)
# cada función devuelve una fuente con tamaño específico

FONT_PATH = "PressStart2P-Regular.ttf"

def dibujar_paletas(ventana, rect, jugador=None):
    # dibuja la paleta de un jugador en la ventana
    pygame.draw.rect(ventana, constantes.COLOR_PALETAS, rect)

def cargar_fuente_menu():
    # fuente para textos del menú
    return pygame.font.Font(FONT_PATH, constantes.FUENTE_MENU_SIZE)

def cargar_fuente_nombres():
    # fuente para mostrar los nombres de los jugadores
    return pygame.font.Font(FONT_PATH, constantes.FUENTE_NOMBRES_SIZE)

def cargar_fuente_puntaje():
    # fuente para mostrar el puntaje en pantalla
    return pygame.font.Font(FONT_PATH, constantes.FUENTE_PUNTAJE_SIZE)

def cargar_fuente_mensaje():
    # fuente para mensajes temporales
    return pygame.font.Font(FONT_PATH, constantes.FUENTE_MENSAJE_SIZE)