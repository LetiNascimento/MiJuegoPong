"""Archivo principal del juego (Pong)

En este archivo encontramos:
1. Función principal (main) que inicia el juego y el bucle del menú.
2. Bucle principal del juego donde se maneja la lógica.
3. Funciones auxiliares para mostrar puntajes, confirmar salida y dibuajr elementos"""

import pygame # importo libreria de pygame
pygame.init()
pygame.mixer.init()
import constantes # importo mis constantes y configuraciones
import menu # importo funciones que muestran el menú y los scores
import sys # importo sys para cerrar el programa completamente
import recursos # importo recursos como imágenes, sonidos y funciones de dibujo
from score_manager import guardar_score, limpiar_scores 
import random # importo random para elegir direcciones aleatorias en la pelota
import os

# FUNCIÓN: CONFIRMAR SALIDA
def confirmar_salida(screen, font):
    """ def confirmar_salida Muestra un cartel de confirmación cuando el usuario intenta volver atrás"""
    
    txt = font.render("Volver al menú? (S/N)", True, constantes.COLOR_BLANCO)
    rect = txt.get_rect(center=(constantes.ANCHO // 2, constantes.ALTO // 2))
    
    confirmando = True

    while confirmando:
        # fondo negro para limpiar pantalla
        screen.fill(constantes.COLOR_NEGRO)
        screen.blit(txt, rect)
        pygame.display.flip()
        
        # manejo de eventos del teclado
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return True # si cierra ventana, confirmamos salida
            
            if evento.type == pygame.KEYDOWN:
                #tecla S para salir
                if evento.key == pygame.K_s:
                    return True
                
                #tecla N para cancelar
                if evento.key == pygame.K_n:
                    return False
    
# FUNCIÓN: MOSTRAR PANTALLA DE PUNTAJES
def pantalla_score():
    """Muestra en pantalla el top de puntajes guardados en scores.txt 
    y permite limpiarlos con tecla C - clean
    """
    # creo la ventana para esta pantalla
    screen = pygame.display.set_mode((constantes.ANCHO, constantes.ALTO))
    pygame.display.set_caption("Scores")

    # cargo la fuente
    font = recursos.cargar_fuente_puntaje()

    mostrando = True

    while mostrando:

        # dibuja la pantalla de puntajes
        screen.fill(constantes.COLOR_NEGRO)

        #llamo a la función que dibuja las tarjetas de puntaje
        menu.mostrar_scores(screen, font)

        pygame.display.flip()

        # manejo de eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                mostrando = False
            
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    #pide confirmar para volver al menú
                    if confirmar_salida(screen, font):
                        mostrando = False

                elif evento.key == pygame.K_c:
                    # borra el contenido del archivo de scores
                    with open("scores.txt", "w") as f:
                        f.write("")
            
def juego_principal(jugador1, jugador2):
    """
    Ejecuta una partida completa entre jugador1 y jugador 2.
    """
    # inicializa venta y música       
    ventana = pygame.display.set_mode((constantes.ANCHO, constantes.ALTO))
    pygame.display.set_caption('Pong') #creo la pantalla, le paso el tamaño buscando en mi archivo definiciones.
    
    reloj = pygame.time.Clock() # controlador de FPS
    

    # crea paletas y pelota como rectángulos de pygame
    # paletas:
    paleta_izq = pygame.Rect(
        50, 
        (constantes.ALTO // 2) - (constantes.PALETA_ALTO // 2),
        constantes.PALETA_ANCHO,
        constantes.PALETA_ALTO
        ) 
    
    paleta_der = pygame.Rect(
        constantes.ANCHO - 50 - constantes.PALETA_ANCHO,
        (constantes.ALTO // 2) - (constantes.PALETA_ALTO // 2),
        constantes.PALETA_ANCHO,
        constantes.PALETA_ALTO
        )
    
    # pelota:
    pelota = pygame.Rect(
        (constantes.ANCHO // 2) - (constantes.PELOTA_TAMANO // 2),
        (constantes.ALTO // 2) - (constantes.PELOTA_TAMANO // 2),
        constantes.PELOTA_TAMANO,
        constantes.PELOTA_TAMANO
        )
    
    # velocidad de la pelota y multiplicador para aumentar velocidad
    pelota_vel_x = constantes.VELOCIDAD_PELOTA
    pelota_vel_y= constantes.VELOCIDAD_PELOTA
    multiplicador = 0.5 # para aumentar velocidad con cada punto
   
    # puntajes iniciales
    puntaje_i = 0
    puntaje_d = 0

    # fuente puntaje
    fuente_puntaje = recursos.cargar_fuente_puntaje()


    jugando = True
    while jugando:
        """Este es el bucle principal de mi juego."""
    
    # manejo de eventos

        for evento in pygame.event.get(): 
            if evento.type == pygame.QUIT:
                jugando = False

            if evento.type == pygame. KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    if confirmar_salida(ventana, fuente_puntaje):
                        jugando = False
    
    # estado del teclado para mover paletas
        teclas = pygame.key.get_pressed() 
      
    
    # movimiento PALETA IZQUIERDA (W y S)
        if teclas[pygame.K_w]:
            paleta_izq.y -= constantes.VELOCIDAD_PALETA
        if teclas[pygame.K_s]:
            paleta_izq.y += constantes.VELOCIDAD_PALETA

    # movimiento PALETA DERECHA (flecha arriba y abajo)
        if teclas[pygame.K_UP]:
            paleta_der.y -= constantes.VELOCIDAD_PALETA
        if teclas[pygame.K_DOWN]:
            paleta_der.y += constantes.VELOCIDAD_PALETA
   
    # limite de movimiento en pantalla (PALETAS) para que actuen solamente 
    # dentro de la ventana sin pasar al campo de score
        paleta_izq.y = max(
            constantes.LIMITE_PANTALLA_SUP, 
            min(paleta_izq.y, constantes.ALTO - constantes.PALETA_ALTO)
            )

        paleta_der.y = max(
            constantes.LIMITE_PANTALLA_SUP, 
            min(paleta_der.y, constantes.ALTO - constantes.PALETA_ALTO)
            )

        
        # actualizacion/movimiento de PELOTA

        pelota.x += pelota_vel_x
        pelota.y += pelota_vel_y

        # rebote contra el borde superior/inferior
        if pelota.top <= constantes.LIMITE_PANTALLA_SUP or pelota.bottom >= constantes.ALTO:
            pelota_vel_y *= -1 # invierto dirección vertical

        # rebote con paletas
        if pelota.colliderect(paleta_izq) or pelota.colliderect(paleta_der):
            pelota_vel_x *= -1 # invierto dirección horizontal
            if menu.sonido_activado: #condiciono el sonido
                recursos.sonido_golpe.play()
    
                 

        # PUNTAJES (jugador1 y jugador2)

        # punto para jugador derecho (la pelota salió por la izquierda)
        if pelota.left <= 0:
            puntaje_d += 1
            multiplicador += 0.2 # aumento velocidad general

            
            dir_x = random.choice([-1, 1]) # nueva dirección aleatória 
            dir_y = random.choice([-1, 1])

            pelota_vel_x = constantes.VELOCIDAD_PELOTA * multiplicador * dir_x
            pelota_vel_y = constantes.VELOCIDAD_PELOTA * multiplicador * dir_y
            pelota.center = (constantes.ANCHO // 2, constantes.ALTO // 2)
            if menu.sonido_activado: #condiciono el sonido
                recursos.sonido_score.play()

        # punto para jugador izquierdo (la pelota salió por la derecha)
        if pelota.right >= constantes.ANCHO:
            puntaje_i += 1
            multiplicador += 0.2

            dir_x = random.choice([-1, 1])
            dir_y = random.choice([-1, 1])

            pelota_vel_x = constantes.VELOCIDAD_PELOTA * multiplicador * dir_x
            pelota_vel_y = constantes.VELOCIDAD_PELOTA * multiplicador * dir_y
            pelota.center = (constantes.ANCHO // 2, constantes.ALTO // 2)
            if menu.sonido_activado: #condiciono el sonido
                recursos.sonido_score.play()

        # Dibujado en pantalla:                     
        # dibujo imagen de fondo para que cubra toda la ventana
        ventana.blit(recursos.fondo_juego, (0, 0))

        # dibujo barra superior donde se muestran puntajes
        pygame.draw.rect(ventana, constantes.COLOR_MARCADOR_PUNTAJE,
                        (0, 0, constantes.ANCHO, constantes.LIMITE_PANTALLA_SUP))
        
                   
        # dibujo de las paletas y la pelota
        recursos.dibujar_paletas(ventana, paleta_izq, jugador='izq')
        recursos.dibujar_paletas(ventana, paleta_der, jugador='der')
        ventana.blit(recursos.pelota_img, pelota)
        
        # HUD de mi juego
        # todo lo que aparece en pantalla encima del juego, en mi caso son los nombres y puntajes

        nombre1 = fuente_puntaje.render(f"{jugador1} - {puntaje_i}", True, constantes.COLOR_BLANCO)
        nombre2 = fuente_puntaje.render(f"{jugador2} - {puntaje_d}", True, constantes.COLOR_BLANCO)
        
        ventana.blit(nombre1, (20, 20))
        ventana.blit(nombre2, (constantes.ANCHO - 250, 20))

        fuente_mensaje = pygame.font.Font(constantes.FUENTE_PRINCIPAL, constantes.FUENTE_PUNTAJE_SIZE)
        mensaje_esc = fuente_mensaje.render("Presiona ESC para volver al menú",
        True, constantes.COLOR_BLANCO)
        ventana.blit(mensaje_esc, (constantes.ANCHO - mensaje_esc.get_width() - 
                                   20, constantes.ALTO - 40))

        pygame.display.flip() # actualizo toda la pantalla
        reloj.tick(constantes.FPS) # limito FPS

    # guardar puntajes al finalizar la partida
    guardar_score(jugador1, puntaje_i)
    guardar_score(jugador2, puntaje_d)

def main():
    """ Función principal que maneja el menú y la ejecución del juego."""
    pygame.font.init()

    ventana = pygame.display.set_mode((constantes.ANCHO, constantes.ALTO))
    pygame.display.set_caption("Pong")

    pygame.mixer.music.stop()
    pygame.mixer.music.load(os.path.join(recursos.SND_DIR,"fondogame.mp3"))
    pygame.mixer.music.set_volume(1)
    pygame.mixer.music.play(-1) # reproducción infinita del fondo musical

    corriendo = True

    while corriendo:

        # espero a que el jugador seleccione una opción del menú
        opcion = menu.mostrar_menu(ventana)

        if opcion == "jugar":
            # pedir nombres y empezar partida
            jugador1 = menu.pedir_nombre("Jugador 1")
            jugador2 = menu.pedir_nombre("Jugador 2")
            juego_principal(jugador1, jugador2)
            

        elif opcion == "scores":
            viendo_scores = True

            fuente_menu = recursos.cargar_fuente_menu()

            # bucle de la pantalla de scores
            while viendo_scores:
                for evento in pygame.event.get():
                    if evento.type == pygame.QUIT:
                        corriendo = False
                        viendo_scores = False

                    if evento.type == pygame.KEYDOWN:
                        if evento.key == pygame.K_ESCAPE:
                            viendo_scores = False

                        elif evento.key == pygame.K_c:
                            limpiar_scores()
                
                            ventana.fill((0, 0, 0))
                            txt = fuente_menu.render("Scores Limpiados!", True, (200, 255, 200))
                            ventana.blit(txt, (40, 40))
                            pygame.display.flip()
                            
                            pygame.time.delay(1000)



                ventana.fill((0, 0, 0))
                menu.mostrar_scores(ventana, fuente_menu)
                pygame.display.flip() 

        elif opcion == "salir":
            corriendo = False      
                
# EJECUCIÓN DEL PROGRAMA 
if __name__ == "__main__":
    main()

pygame.quit() # cierra todos los módulos de pygame
sys.exit() # termina la ejecución del script