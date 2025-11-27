
"""
Este archivo contiene todas las constantes del juego Pong.
Son todos valores estáticos que se usan en todo el programa.

"""
# CONFIGURACIÓN DE LA PANTALLA:

ANCHO = 800 # ancho de la ventana principal
ALTO = 600 # alto de la ventana principal

# COLORES UTILIZADOS:

COLOR_BLANCO = (255,255,255)
COLOR_NEGRO = (0,0,0)
COLOR_MARCADOR_PUNTAJE = (30, 30, 30)
COLOR_PALETAS = (255, 140, 0)

# COLORES DEL DEGRADADO DEL MENÚ:

COLOR_DEGRADADO_SUP = (10, 60, 10)
COLOR_DEGRADADO_INF = (0, 120, 0)

# MEDIDAS Y CONFIGURACIONES DEL JUEGO:

PALETA_ANCHO = 10
PALETA_ALTO = 100
PELOTA_TAMANO = 70

VELOCIDAD_PALETA = 3
VELOCIDAD_PELOTA = 4 # velocidad inicial


FPS = 60 # cuadros por segundo

LIMITE_PANTALLA_SUP = 90 # limite del area superior adonde van los puntajes)

# FUENTES:
# ruta del archivo de fuente principal

FUENTE_PRINCIPAL = "PressStart2P-Regular.ttf"

# Tamaños usados en el juego

FUENTE_MENU_SIZE = 20
FUENTE_NOMBRES_SIZE = 15
FUENTE_PUNTAJE_SIZE = 15
FUENTE_MENSAJE_SIZE = 12


# ARCHIVOS DEL SISTEMA
# archivo adonde guardo los puntajes

SCORE_FILE = "scores.txt"

# TARJETAS SCORE CONFIG
# colores

CARD_COLOR = (25, 25, 25)
CARD_BORDER_COLOR = (80, 80, 80)
CARD_RADIUS = 20

COLOR_RANK = (255, 220, 80)
COLOR_SCORE = (200, 255, 200)
COLOR_SCORE_TEXT = (255, 255, 255)

#dimensiones

CARD_WIDTH = ANCHO - 200
CARD_HEIGHT = 15
CARD_START_X = 100
CARD_START_Y = 150
CARD_SPACING = 15
CARD_BORDER_RADIUS = 12
CARD_BORDER_WIDTH = 2
