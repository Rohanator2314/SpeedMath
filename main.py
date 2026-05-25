import setup, time, speedmath, algebra, numguess, db, re, geometry, functions
from pyfiglet import Figlet
from colorama import init
init()


def game_picker():
    print("\033[1;32m")
    choice = int(re.sub("[^1-4]", "", input("What game would you like to play? \n1. Speed Math Basic\n2. Algebra X\n3. Geometry Galore\n4. Guess the number\nEnter number: ")) or 4)
    if choice == 1:
        speedmath.speedmath()
    elif choice == 2:
        algebra.algebra()
    elif choice == 3:
        geometry.geometry()
    elif choice == 4:
        numguess.numguess()
    else:
        print("Invalid Input")


def start_sequence():
    fig = Figlet(font="small")
    print("\033[1;36m")
    functions.clear()

    print(fig.renderText("Rohanator games Presents"))
    time.sleep(1.89)
    functions.clear()

    print(fig.renderText("A Nudgee College Production"))
    time.sleep(2.53)
    functions.clear()

    print("\033[1;34m")
    fig = Figlet(font="speed")
    print(fig.renderText("Speed Math"))
    time.sleep(0.47)
    functions.clear()

    print("\033[1;35m")
    fig = Figlet(font="cricket")
    print(fig.renderText("Algebra X"))
    time.sleep(0.47)
    functions.clear()

    print("\033[1;31m")
    fig = Figlet(font="larry3d")
    print(fig.renderText("Geometry Galore"))
    time.sleep(0.47)
    functions.clear()

    print("\033[1;32m")
    fig = Figlet(font="chunky")
    print(fig.renderText("Guess the Number!!"))
    time.sleep(0.47)
    functions.clear()

    print("\033[1;33m")
    fig = Figlet(font="digital")
    print(fig.renderText("Comming Soon"))
    time.sleep(0.47)
    functions.clear()

# Prerequisites
conf_check = setup.check_config()
if conf_check is True:
    time.sleep(2)

conf = db.get_conf()

# Start Sequence
if conf.get("SS"):
    start_sequence()

print("\033[1;36m")
fig = Figlet(font="small")
print(fig.renderText("Math Game Selector"))
time.sleep(2)


# Begin Game
try:
    game_picker()
except:
    print("\033[1;31m")
    print("Error, resetting...")
    time.sleep(1)
    functions.clear()

# Prevent Instant Close
while True:
    print("\033[1;31m")
    e = (input("Do you want to exit? (type 's' for setup)\n") or "yes")
    functions.clear()

    if e[0].lower() in ["y", "q"]:
        break
    elif e[0].lower() == "s":
        setup.setup_conf()
    else:
        try:
            game_picker()
        except:
            print("\033[1;31m")
            print("Error, resetting...")
            time.sleep(1)
            functions.clear()
