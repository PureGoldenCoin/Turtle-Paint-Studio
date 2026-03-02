import turtle
import random

# ------------------------
# Setup
# ------------------------
turtle.colormode(255)
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Turtle Paint Studio")

t = turtle.Turtle()
t.speed(3)
t.shape("turtle")
t.pensize(3)

# Rainbow colors
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
color_index = 0

# Pen state and size
pen_down = True
pen_size = 3

# Speed boost
boost = False

# Color toggles
red_on = False
green_on = False
blue_on = False

# ------------------------
# Movement Functions
# ------------------------
def rot_left():
    t.left(10)

def rot_right():
    t.right(10)

def forward():
    global color_index
    if red_on:
        t.pencolor("red")
    elif green_on:
        t.pencolor("green")
    elif blue_on:
        t.pencolor("blue")
    else:
        t.pencolor(colors[color_index])
        color_index = (color_index + 1) % len(colors)
    t.forward(10)
    x, y = t.xcor(), t.ycor()
    if x > 300 or x < -300 or y > 300 or y < -300:
        t.undo()

def back():
    global color_index
    if red_on:
        t.pencolor("red")
    elif green_on:
        t.pencolor("green")
    elif blue_on:
        t.pencolor("blue")
    else:
        t.pencolor(colors[color_index])
        color_index = (color_index + 1) % len(colors)
    t.backward(10)
    x, y = t.xcor(), t.ycor()
    if x > 300 or x < -300 or y > 300 or y < -300:
        t.undo()

# ------------------------
# Brush / Pen Functions
# ------------------------
def toggle_pen():
    global pen_down
    pen_down = not pen_down
    if pen_down:
        t.pendown()
    else:
        t.penup()

def pen_size_bigger():
    global pen_size
    pen_size += 1
    t.pensize(pen_size)

def pen_size_smaller():
    global pen_size
    if pen_size > 1:
        pen_size -= 1
        t.pensize(pen_size)

# ------------------------
# Color Toggle Functions
# ------------------------
def toggle_red():
    global red_on
    red_on = not red_on

def toggle_green():
    global green_on
    green_on = not green_on

def toggle_blue():
    global blue_on
    blue_on = not blue_on

# ------------------------
# Visual / Fun Functions
# ------------------------
def change_color():
    t.color(random.randint(0,255), random.randint(0,255), random.randint(0,255))

def draw_star():
    pen_was_down = t.isdown()
    t.pendown()
    t.begin_fill()
    for _ in range(5):
        t.forward(20)
        t.right(144)
    t.end_fill()
    if not pen_was_down:
        t.penup()

def draw_circle():
    pen_was_down = t.isdown()
    t.pendown()
    t.begin_fill()
    t.circle(15)
    t.end_fill()
    if not pen_was_down:
        t.penup()

def draw_square():
    pen_was_down = t.isdown()
    t.pendown()
    t.begin_fill()
    for _ in range(4):
        t.forward(30)
        t.right(90)
    t.end_fill()
    if not pen_was_down:
        t.penup()

def draw_triangle():
    pen_was_down = t.isdown()
    t.pendown()
    t.begin_fill()
    for _ in range(3):
        t.forward(30)
        t.right(120)
    t.end_fill()
    if not pen_was_down:
        t.penup()

def confetti():
    x, y = t.xcor(), t.ycor()
    for _ in range(10):
        dot_x = x + random.randint(-20, 20)
        dot_y = y + random.randint(-20, 20)
        t.penup()
        t.goto(dot_x, dot_y)
        t.pendown()
        t.dot(random.randint(5, 10), random.choice(colors))
    if pen_down:
        t.penup()
        t.goto(x, y)
        t.pendown()

def clear():
    t.clear()

def toggle_boost():
    global boost
    boost = not boost
    t.speed(6 if boost else 3)

# ------------------------
# Key Bindings
# ------------------------
screen.listen()
screen.onkey(rot_left, "Left")
screen.onkey(rot_right, "Right")
screen.onkey(forward, "Up")
screen.onkey(back, "Down")
screen.onkey(toggle_pen, "p")  # changed from "b" to avoid conflict
screen.onkey(pen_size_bigger, "]")
screen.onkey(pen_size_smaller, "[")
screen.onkey(change_color, "c")
screen.onkey(draw_star, "s")
screen.onkey(draw_circle, "o")
screen.onkey(draw_square, "q")
screen.onkey(draw_triangle, "t")
screen.onkey(confetti, "d")
screen.onkey(clear, "space")
screen.onkey(toggle_boost, "Shift_L")

# Color toggle keys
screen.onkey(toggle_red, "r")
screen.onkey(toggle_green, "g")
screen.onkey(toggle_blue, "b")

# ------------------------
# Start Drawing
# ------------------------
t.pendown()  # start with pen down
turtle.done()
