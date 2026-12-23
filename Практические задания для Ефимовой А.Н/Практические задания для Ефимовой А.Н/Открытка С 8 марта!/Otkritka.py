import turtle

t = turtle.Turtle()
t.speed(250)
t.hideturtle()
screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.setup(width=800, height=700)

# =====================================================
# ПАРА 1 — СОЛНЫШКО
# =====================================================
LIGHT_COLOR = "orange"
LIGHT_NUMBER = 16
LIGHT_WIDTH = 6
LIGHT_FORWARD = 90
SUN_COLOR = "yellow"
SUN_RADIUS = 60

t.color(LIGHT_COLOR)
t.width(LIGHT_WIDTH)
for i in range(LIGHT_NUMBER):
    t.penup()
    t.goto(300, 250)
    t.pendown()
    t.setheading(i * 22.5)
    t.forward(LIGHT_FORWARD)
t.width(1)
t.penup()
t.goto(280, 190)
t.pendown()
t.color(SUN_COLOR)
t.begin_fill()
t.circle(SUN_RADIUS)
t.end_fill()

# =====================================================
# ПАРА 2 — ОБЛАКО
# =====================================================
CLOUD_COLOR = "white"
t.color(CLOUD_COLOR)
SNAKE_CASE = [
    (100, 280, 40),
    (70, 290, 30),
    (130, 290, 30),
    (50, 270, 25),
    (150, 270, 25),
    (100, 260, 35)
]
for circle_x, circle_y, radius in SNAKE_CASE:
    t.penup()
    t.goto(circle_x,  circle_y - radius)
    t.pendown()
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

# =====================================================
# ПАРА 3 — ЦВЕТОК
# =====================================================

STEM_COLOR = "darkgreen"
STEM_WIDTH = 4
STEM_LENGTH = 120
PETAL_COUNT = 8
PETAL_RADIUS = 30
PETAL_COLOR  = "pink"
CENTER_RADIUS = 20
CENTER_COLOR = "yellow"

t.color(STEM_COLOR)
t.width(STEM_WIDTH)
t.penup()
t.goto(0, -300)
t.pendown()
t.setheading(90)
t.forward(STEM_LENGTH)
t.width(1)
t.color(PETAL_COLOR)
for i in range(PETAL_COUNT):
    t.penup()
    t.goto(0, -180)
    t.pendown()
    t.setheading(i * 45)
    t.begin_fill()
    t.circle(PETAL_RADIUS)
    t.end_fill()
t.penup()
t.goto(-13, -195)
t.pendown()
t.color(CENTER_COLOR)
t.begin_fill()
t.circle(CENTER_RADIUS)
t.end_fill()

# =====================================================
# ПАРА 4 — СЕРДЕЧКО
# =====================================================

COLOR_HEART = "red"
HEART_LENGHT = 62
HEART_CIRCLE = -35

t.penup()
t.goto(-300, 50)
t.pendown()
t.color(COLOR_HEART)
t.begin_fill()
t.setheading(140)
t.forward(HEART_LENGHT)
t.circle(HEART_CIRCLE, 200)
t.setheading(60)
t.circle(HEART_CIRCLE, 200)
t.forward(HEART_LENGHT)
t.end_fill()

# НАДПИСЬ
COLOR_GLAVNIY = "purple"
COLOR_SREDNIY = "deeppink"
COLOR_NIJNIY = "blue"
GLAVNIY_FONT_SIZE = 36
SREDNIY_FONT_SIZE = 20
NIJNIY_FONT_SIZE = 14
GLAVNIY_TEXT = "С 8 Марта!"
SREDNIY_TEXT = "Дорогие женщины!"
NIJNIY_TEXT = "Пусть каждый день будет ярким!"

t.penup()
t.goto(0, 30)
t.pendown()
t.color(COLOR_GLAVNIY)
t.write(GLAVNIY_TEXT, align="center", font=("Arial", GLAVNIY_FONT_SIZE, "bold"))
t.penup()
t.goto(0, 0)
t.pendown()
t.color(COLOR_SREDNIY)
t.write(SREDNIY_TEXT, align="center", font=("Arial", SREDNIY_FONT_SIZE, "italic"))
t.penup()
t.goto(0, -30)
t.pendown()
t.color(COLOR_NIJNIY)
t.write(NIJNIY_TEXT, align="center", font=("Arial", NIJNIY_FONT_SIZE, "normal"))

# =====================================================
# ПАРА 5 — ТРАВА
# =====================================================

GRASS_COLOR = "green"
BLADE_COUNT = 36
BLADE_HEIGHT = 3
START_X = 70
START_Y = 30
X_MULTIPLAER = 25

t.color(GRASS_COLOR)
for i in range(BLADE_COUNT):
    t.penup()
    t.goto(-375 + i * X_MULTIPLAER, -350)
    t.pendown()
    d = 1 if i % 2 == 0 else -1
    t.setheading(75 + (i % 5) * 10)
    t.width(BLADE_HEIGHT - (i % 2))
    n = START_X + (i % START_Y)
    for j in range(int(n / 10)):
        t.forward(10)
        t.left(5 * d)
    t.width(1)

turtle.done()