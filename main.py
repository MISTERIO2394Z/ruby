import turtle
import math

# =========================
# CONFIGURACIÓN DE LA VENTANA
# =========================
window = turtle.Screen()
window.bgcolor("#F7E7E7")
window.title("Tres Gerberas Palo Rosa")

# Turtle principal
flor = turtle.Turtle()
flor.speed(0)
flor.hideturtle()

# Colores
PALO_ROSA = "#D98C8C"
PALO_ROSA_CLARO = "#E8A9A9"
CENTRO = "#704214"
CENTRO_CLARO = "#9A5A24"
TALLO = "#3D7A3A"
HOJA = "#4F9145"


# =========================
# DIBUJAR UN PÉTALO
# =========================
def petalo(t, tamaño=45):
    t.begin_fill()

    for _ in range(2):
        t.circle(tamaño, 60)
        t.left(120)

    t.end_fill()


# =========================
# DIBUJAR CENTRO DE LA FLOR
# =========================
def centro_flor(t, radio=22):
    t.penup()
    t.goto(t.xcor(), t.ycor() - radio)
    t.setheading(0)
    t.pendown()

    t.color(CENTRO, CENTRO)
    t.begin_fill()
    t.circle(radio)
    t.end_fill()

    # Pequeños detalles del centro
    t.color(CENTRO_CLARO)

    for angulo in range(0, 360, 30):
        x = t.xcor() + math.cos(math.radians(angulo)) * (radio * 0.65)
        y = t.ycor() + math.sin(math.radians(angulo)) * (radio * 0.65)

        t.penup()
        t.goto(x, y)
        t.dot(5, CENTRO_CLARO)

    t.penup()


# =========================
# DIBUJAR UNA GERBERA
# =========================
def gerbera(x, y, tamaño=1):
    # -------------------------
    # PÉTALOS
    # -------------------------
    flor.penup()
    flor.goto(x, y)
    flor.setheading(0)

    flor.color(PALO_ROSA, PALO_ROSA)

    cantidad_petalos = 16

    for i in range(cantidad_petalos):
        flor.penup()
        flor.goto(x, y)
        flor.setheading(i * (360 / cantidad_petalos))

        # Retroceder un poco para que los pétalos nazcan desde el centro
        flor.backward(8 * tamaño)

        flor.pendown()
        petalo(flor, 42 * tamaño)

    # Segunda capa de pétalos
    flor.color(PALO_ROSA_CLARO, PALO_ROSA_CLARO)

    for i in range(cantidad_petalos):
        flor.penup()
        flor.goto(x, y)
        flor.setheading(
            i * (360 / cantidad_petalos) + (180 / cantidad_petalos)
        )

        flor.backward(5 * tamaño)

        flor.pendown()
        petalo(flor, 32 * tamaño)

    # -------------------------
    # CENTRO
    # -------------------------
    flor.penup()
    flor.goto(x, y - (22 * tamaño))
    flor.setheading(0)

    flor.color(CENTRO, CENTRO)
    flor.begin_fill()
    flor.circle(22 * tamaño)
    flor.end_fill()

    # Detalles del centro
    flor.color(CENTRO_CLARO)

    for i in range(18):
        angulo = i * 20
        radio = 13 * tamaño

        px = x + math.cos(math.radians(angulo)) * radio
        py = y + math.sin(math.radians(angulo)) * radio

        flor.penup()
        flor.goto(px, py)
        flor.dot(4 * tamaño, CENTRO_CLARO)


# =========================
# DIBUJAR TALLO
# =========================
def tallo(x, y, largo):
    flor.penup()
    flor.goto(x, y - 20)
    flor.setheading(-90)
    flor.color(TALLO)
    flor.pensize(7)
    flor.pendown()
    flor.forward(largo)


# =========================
# DIBUJAR UNA HOJA
# =========================
def hoja(x, y, angulo, tamaño=1):
    flor.penup()
    flor.goto(x, y)
    flor.setheading(angulo)

    flor.color(HOJA, HOJA)
    flor.pensize(2)

    flor.begin_fill()

    flor.circle(35 * tamaño, 45)
    flor.left(135)
    flor.circle(35 * tamaño, 45)

    flor.end_fill()


# =========================
# DIBUJAR LAS 3 GERBERAS
# =========================

# Tallos primero
tallo(-90, 100, 250)
tallo(0, 120, 280)
tallo(90, 100, 250)

# Hojas de la gerbera izquierda
hoja(-90, -40, 210, 1)
hoja(-90, -110, -30, 0.9)

# Hojas de la gerbera central
hoja(0, -60, 150, 1)
hoja(0, -130, 30, 0.9)

# Hojas de la gerbera derecha
hoja(90, -40, -30, 1)
hoja(90, -110, 210, 0.9)

# Gerberas
gerbera(-90, 100, 0.9)
gerbera(0, 120, 1.05)
gerbera(90, 100, 0.9)


# =========================
# DETALLES DECORATIVOS
# =========================

# Pequeños puntos alrededor para darle un toque bonito
flor.penup()
flor.color("#E6B1B1")

for angulo in range(0, 360, 30):
    x = math.cos(math.radians(angulo)) * 260
    y = math.sin(math.radians(angulo)) * 170 - 50

    flor.goto(x, y)
    flor.dot(4)


# Ocultar turtle
flor.hideturtle()

# Mantener ventana abierta
window.exitonclick()