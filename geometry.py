import db, time, random, functions
from pyfiglet import Figlet
from time import perf_counter as count

mark = 0


def lb(name, score):
    # Add leaderboard Entry
    leaderboard_data = (name, score)
    db.add_db(leaderboard_data, 3)


def questions(i, turtle, text):
    global mark

    print("\033[1;32m")
    # Variables
    len = db.get_conf()["DIFFICULTY"] * 6
    scale = 25
    xlen = random.randint(1, len) * scale
    ylen = random.randint(1, len) * scale
    measure_type = random.randint(1, 2)
    measure = {
        1: "area",
        2: "perimeter",
    }

    print(str(i) + ". For the following shape, determine the " + measure[measure_type])
    time.sleep(2)

    screen = turtle.getscreen()

    turtle.penup()
    turtle.goto(xlen / 2, ylen / 2)
    turtle.right(90)
    turtle.pendown()

    for n in range(4):
        if n % 2 == 0:
            turtle.forward(ylen)
            turtle.right(90)
        else:
            turtle.forward(xlen)
            turtle.right(90)

    # Write side lengths
    style = ("monospace", 22, "bold")
    text.hideturtle()
    text.penup()
    text.goto(0, ((ylen / -2) - 30))
    text.write(str(int(xlen/scale)), font=style, align="center")
    text.goto((xlen / 2) + 30, -10)
    text.write(str(int(ylen/scale)), font=style, align="center")

    question = ("What do you think the " + measure[measure_type] + " is?\n= ")
    guess = float(input(question))
    turtle.reset()
    text.reset()
    turtle.color("magenta")
    text.color("aqua")

    if measure_type == 1:
        ans = (xlen / scale) * (ylen / scale)
    else:
        ans = (xlen / scale * 2) + (ylen / scale * 2)
    if guess == ans:
        print("Correct!!")
        mark += 1
    else:
        print("\033[1;31m")
        mark -= 1
        print("Incorrect, answer was:", str(ans) + ". Try again: ")
        questions(i, turtle, text)


def game():
    from turtle import Turtle, Screen

    print("\033[1;34m")

    name = functions.get_name()

    screen = Screen()
    screen.setup(width=800, height=600)
    screen.bgcolor("black")

    turtle = Turtle()
    turtle.color("magenta")
    turtle.pensize(3)

    text = Turtle()
    text.color("aqua")

    start_time = count()
    for i in range(12):
        questions(i+1, turtle, text)
    end_time = count()
    screen.bye()

    # Determine Score
    score = round(end_time - start_time, 2)

    # Determine Mark
    global mark
    functions.mark(score, mark)
    mark = 0

    # Send to leaderboard
    print("Showing you your leaderboard status now...")
    lb(name, score)

    print("\n" * 10)


def geometry():
    # Start Sequence
    functions.clear()
    print("\033[1;31m")
    fig = Figlet(font="larry3d")
    print(fig.renderText("Geometry Galore"))
    time.sleep(2)
    fig = Figlet(font="digital")
    print(fig.renderText("BY ROHAN SHIRKHEDKAR"))
    time.sleep(1)

    print("\033[1;35m")
    print("+ - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
    print("| Welcome to Geometry Galore!!!                                                                         |")
    print("| Find the perimeter/area in randomly generated squares as fast as you can                              |")
    print("| You will be given a mark out of 12 as well as a grade at the end (This wont go on the leaderboard)    |")
    print("÷ - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - ×")
    time.sleep(1)
    print("\n")
    game()
