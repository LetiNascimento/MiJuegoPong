# MiJuegoTenis (Pong)

Juego de **Pong** desarrollado en Python con **Pygame**. Una versión clásica de tenis de mesa donde dos jugadores pueden competir en la misma computadora.

---

## 🎮 Características

* Juego para 2 jugadores (usando teclado).

  * Jugador 1: `W` (arriba), `S` (abajo)
  * Jugador 2: `↑` (arriba), `↓` (abajo)
* Puntajes en pantalla con HUD y nombres de jugadores.
* Sonidos:

  * `clasic_click` al entrar en pantallas.
  * `returnSound` al volver al menú.
  * `tap_ball_pong` al golpear la pelota.
  * `score` al anotar punto.
* Fondo musical durante la partida.
* Pantalla de puntajes (`scores`) con opción de limpiar (`C`).

---

## 🛠 Requisitos

* Python 3.x
* [Pygame](https://www.pygame.org/news)

Instalación de Pygame:

```bash
pip install pygame
```

---

## 🚀 Cómo correr el juego

1. Clonar este repositorio:

```bash
git clone <URL-DE-TU-REPO>
```

2. Entrar a la carpeta del proyecto:

```bash
cd MiJuegoTenis
```

3. Ejecutar el juego:

```bash
python main.py
```

---

## 📂 Estructura de archivos

```
MiJuegoTenis/
│
├─ imagenes/        # Sprites del juego
│  ├─ pelota2.png
│  └─ fondo.png
├─ sonidos/         # Sonidos y música
│  ├─ clasic_click.wav
│  ├─ returnSound.wav
│  ├─ tap_ball_pong.wav
│  ├─ score.wav
│  └─ fondogame.mp3
├─ constantes.py    # Configuraciones del juego (tamaños, colores, FPS)
├─ recursos.py      # Carga de imágenes, sonidos y fuentes
├─ menu.py          # Funciones para el menú y scores
├─ score_manager.py # Guarda y limpia puntajes
└─ main.py          # Script principal del juego
```

---

## 📝 Notas

* Se recomienda usar **pantalla completa o ventana grande** para que los elementos no queden cortados.
* Los sonidos se pueden activar o desactivar desde la variable `sonido_activado` en `menu.py`.

---

## 👩‍💻 Autora

Leticia Nascimento

---

Si querés, puedo hacer una **versión más corta y visual**, tipo estilo “README de juego indie” que queda más atractivo en GitHub y no tan técnico.

¿Querés que haga esa versión también?
