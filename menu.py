"""Este módulo implementa toda la lógica relacionada con la interfaz de menú del videojuego.
Su propósito principal es ofrecer al jugador una pantalla inicial desde la cual puede seleccionar
diversas opciones: iniciar partida, ver puntajes, activar/ desactivar sonido o salir del juego.

El módulo también incluye funciones secundarias pero esenciales para la UX, como la
carga de nombres de jugadores y la visualización de los puntajes guardados."""

import pygame
from score_manager import leer_scores, limpiar_scores
import constantes
import recursos


sonido_activado = True

""" Def dibujar_degradado_vertical:
Función para dibujar degradados en la superficia recibida."""
def dibujar_degradado_vertical(surface, color_top, color_bottom):
    ancho, alto = surface.get_size() #obtengo las dimensiones de la superficie donde voy a dibujar
    for y in range(alto): #recorro cada coordenada Y de la superficie
        ratio = y / alto #calculo un valor intermedio entre los valores de color top y color bottom para obtener un color que está 'entre' los dos.
        r = int(color_top[0] * (1-ratio) + color_bottom[0] * ratio)
        g = int(color_top[1] * (1-ratio) + color_bottom[1] * ratio)
        b = int(color_top[2] * (1-ratio) + color_bottom[2] * ratio)
        pygame.draw.line(surface, (r, g, b), (0, y), (ancho, y))
        # dibujo una linea horizontal con el color intermedio/interpolado

""" Def mostrar_menu(ventana): 
Función principal del archivo encargada de:
- dibujar pantalla del menú
- escuchar las teclas de usuario
- retornar una acción concreta según la opción elegida"""
def mostrar_menu(ventana):

    # Objeto Clock para controlar los FPD del menú para que no corra demasiado rápido.
    clock = pygame.time.Clock()
    fuente = recursos.cargar_fuente_menu() #carga fuente principal del menú
    fuente_mensaje = pygame.font.Font("PressStart2P-Regular.ttf", 15) #carga fuente secundaria para mensajes transitorios.
    
    # creo la ventana para mostrar el menú
    pygame.display.set_caption("Pong - Menú")

    
    # agrego una variable para mantener el menú abierto hasta elijir una opción
    corriendo = True

    # variables para mostrar mensajes temporales como "sonido ACTIVADO"
    mensaje = ""
    mensaje_timer = 0

    # bucle principal del menú
    while corriendo:
        # procesamentiento de eventos de Pygame (teclas, cerrar, ventada...)
        # si se cierra la ventana, salimos del menú
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "salir"

           # si se presiona una tecla: 
            if evento.type == pygame.KEYDOWN:
                # opcion 1 - iniciar partida
                if evento.key == pygame.K_1:
                    return "jugar"
                
                # opcion 2 - mostrar pantalla de scores
                if evento.key == pygame.K_2:
                    return "scores"
                # opción 3 -activar/desactivar sonido del juego
                if evento.key == pygame.K_3:
                    global sonido_activado
                    sonido_activado = not sonido_activado #alterna True/False

                    # aplico el cambio de volumen según el estado
                    if sonido_activado:
                        pygame.mixer.music.set_volume(1)
                        mensaje = "Sonido ACTIVADO"
                    else:
                        pygame.mixer.music.set_volume(0)
                        mensaje = "Sonido DESACTIVADO"

                    # registro el momento en que se generó el mensaje
                    # para saber cuando dejar de mostrarlo
                    mensaje_timer = pygame.time.get_ticks()

                # opcion 4 - salir del juego
                if evento.key == pygame.K_4:
                    return "salir"
               
                
                
        ## DIBUJO MI MENÚ EN PANTALLA

        # fondo con degradado para darle estética al menú. 
        # Acá estoy reutilizando una variable de superficie
        dibujar_degradado_vertical(ventana, (10,60,10), (0,120,0))

        # texto del menú - opciones numeradas
        ventana.blit(fuente.render("1 - Iniciar partida", True, (255, 255, 255)), (100, 150))
        ventana.blit(fuente.render("2 - Ver scores", True, (255, 255, 255)), (100, 250))
        ventana.blit(fuente.render("3 - Activar/Desactivar sonidos", True, (255, 255, 255)), (100, 350))
        ventana.blit(fuente.render("4 - Salir ", True, (255, 255, 255)), (100, 450))

        # mensaje temporal cuando el jugador activa/desactiva sonido
        if mensaje:
            # muestra durante 1s el mensaje
            if pygame.time.get_ticks() - mensaje_timer < 1000:

                # render del texto con ligera transparencia para efecto visual
                cartel = fuente_mensaje.render(mensaje, True, (200, 200, 200))
                cartel_surface = cartel.convert_alpha() # convierto a un formato que soporta transparencia
                cartel_surface.set_alpha(200) # transparencia
                ventana.blit(cartel_surface, (100, 520))
          
        # actualizo pantalla completa        
        pygame.display.flip()
        # limito el bucle a 60 FPS
        clock.tick(60)

""" Abre una ventana independiente para que el usuario escriba su nombre.
Esta función captura texto en tiempo real usando el sistema de eventos de Pygame
y devuelve el nombre ingresado cuando el jugador presiona ENTER"""
def pedir_nombre(jugador="Jugador"):
    # inicializo pygame
    pygame.init()
    # configuro titulo de la ventana con el nombre del jugador
    pygame.display.set_caption(f"Ingresar nombre - {jugador}")
    # creo una ventana para la carga del nombre
    ventana = pygame.display.set_mode((800, 600))
    # fuente para dibujar los textos 
    fuente = pygame.font.Font("PressStart2P-Regular.ttf", 20)
    # variable que acumula el texto que escribe el jugador
    nombre = ""

    # control de loop principal
    corriendo = True

    while corriendo:
        # procesamiento de eventos de teclado/cerrar ventana
        for evento in pygame.event.get():
            # si el jugador cierra la ventana, devuelvo cadena vacía
            if evento.type == pygame.QUIT:
                return ""
            # el user presiono una tecla
            if evento.type == pygame.KEYDOWN:
                # ENTER - se confirma el nombre
                if evento.key == pygame.K_RETURN:
                    return nombre.strip() # elimino espacios al inicio/fin
                # Retroceso . borra el último carácter
                elif evento.key == pygame.K_BACKSPACE:
                    nombre = nombre[:-1]
                # agrega caracteres imprimibles 
                else:
                    if evento.unicode.isprintable():
                        nombre += evento.unicode

        # dibujo pantalla con fondo gris oscuro
        ventana.fill((30, 30, 30))

        # texto con la instrucción
        titulo = fuente.render(
            f"{jugador}: escribe tu nombre", 
            True, 
            (255, 255, 255)
            )
        
        # texto que muestra lo que va escribiendo el usuario
        texto = fuente.render(
            nombre, 
            True, 
            (100, 255, 100)
            )

        # renderizo ambos textos en la ventana
        ventana.blit(titulo, (80, 150))
        ventana.blit(texto, (80, 250))

        pygame.display.flip()

""" Dibuja en pantalla la lista de puntajes utilizando un estilo tipo 
"tarjetas arcade"""
def mostrar_scores(ventana, fuente):
    
    scores = leer_scores() #la función asume que existe la función leer_scores que devuelve una lista de tuplas. 
    # (nombre, puntaje) ya ordenada de mayor a menor.
        
    # FONDO y TÍTULO

    # Fondo - esto evita residuos visuales cuando se actualiza cad frame.
    ventana.fill(constantes.COLOR_NEGRO)

    # título centrado - render del titulo centrado en la parte superior 
    
    titulo = fuente.render("PUNTAJES", True, (255,255,255))
    rect_titulo = titulo.get_rect(center=(constantes.ANCHO // 2, 80))
    ventana.blit(titulo, rect_titulo)

    # si no hay scores, mensaje indicando de no hay datos almacenados.

    if not scores:
        vacio = fuente.render("No hay puntajes guardados", True, (200, 200, 200))
        rect_vacio = vacio.get_rect(center=(constantes.ANCHO // 2, constantes.ALTO // 2))
        ventana.blit(vacio, rect_vacio)
        return

    # TARJETAS DE SCORES
    # se dibuja las 10 primeras lineas o menos si hay menos cargadas.
    for i, (nombre, puntaje) in enumerate(scores[:10]):
        # calculo posición evrtical de cada tarjeta
        y = constantes.CARD_START_Y + i * (constantes.CARD_HEIGHT + constantes.CARD_SPACING)
        # armo el rectángulo de la tarjeta
        rect_card = pygame.Rect(
            constantes.CARD_START_X, y,
            constantes.CARD_WIDTH, constantes.CARD_HEIGHT
        )
        # cuerpo de la tarjeta (fondo)
        pygame.draw.rect(
            ventana, 
            constantes.CARD_COLOR, 
            rect_card, 
            border_radius=constantes.CARD_BORDER_RADIUS
            )
        
        # borde de la tarjeta
        pygame.draw.rect(
            ventana, 
            constantes.CARD_BORDER_COLOR, 
            rect_card,
            width=constantes.CARD_BORDER_WIDTH, 
            border_radius=constantes.CARD_RADIUS)
        

        # RANKING ( CONTENIDO DE LA TARJETA)
        # Ranking (1°, 2°...)

        fuente_nombres_tarjeta = pygame.font.Font(constantes.FUENTE_PRINCIPAL, 12)
        num = fuente_nombres_tarjeta.render(f"{i+1}°", True, constantes.COLOR_RANK)
        ventana.blit(num, (rect_card.x + 10, rect_card.y + 10))

        # Nombre del jugador
        nombre_txt = fuente_nombres_tarjeta.render(nombre, True, constantes.COLOR_SCORE_TEXT)
        ventana.blit(nombre_txt, (rect_card.x + 50, rect_card.y + 10))

        # Score DERECHA alineado a la derecha dentro de la tarjeta
        puntaje_txt = fuente_nombres_tarjeta.render(f"{puntaje} pts", True, constantes.COLOR_SCORE_TEXT)
        ventana.blit(puntaje_txt, (rect_card.x + rect_card.width - 70, rect_card.y + 10))

    # INSTRUCCIONES

    ventana.blit(
        fuente.render("ESC → volver al menú", True, (150,150,150)),
        (constantes.CARD_START_X, y + 80),
    )
    ventana.blit(
        fuente.render("C → limpiar scores", True, (150,150,150)),
        (constantes.CARD_START_X, y + 120),
    )
        




    

    
    

  

   

