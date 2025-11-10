import turtle
import time
import random

WIDTH, HEIGHT = 800, 500
COLOURS = ["red", "orange", "navy", "green", "cyan", "blue", "purple", "pink", "grey", "black"]

def getNumOfRacers():
    while True:
        racers = input("Enter number of racers (2-10): ")
        if racers.isdigit():
            racers = int(racers)
        else:
            print("ENTER A NUMBER FOR FUK SAKE!!")
            continue
            
        if 2 <= racers <= 10:
            break
        else:
            print("AYOO you must have between 2 and 10 racers FOOOl!!")
    return racers

def initTurtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("TURTLE RACER")
    
    startLine = turtle.Turtle()
    startLine.speed(3)
    startLine.color("red")
    startLine.penup()
    startLine.setpos(-350, -200)
    startLine.pendown()
    startLine.forward(700)
    startLine.pendown()
    
    finishLine = turtle.Turtle()
    finishLine.speed(3)
    finishLine.color("green")
    finishLine.penup()
    finishLine.setpos(-350, 200)
    finishLine.pendown()
    finishLine.forward(700)
    
def createTurtles(racers):
    random.shuffle(COLOURS)
    colours = COLOURS[:racers]
    print(colours)
    return colours

def race(colours):
    turtles = displayTurtles(colours)
    time.sleep(0.5)
    printGO()
    
    while True:
        for racer in turtles:
            distance = random.randrange(1, 30)
            racer.forward(distance)
            x, y = racer.pos()
            if(y >= 200):
                distance = 0
                winnerColour = colours[turtles.index(racer)]
                return winnerColour
                
            
def displayTurtles(colours):
    turtles = []
    spacingX = WIDTH // (len(colours)+1)
    
    for i, colour in enumerate(colours):
        racer = turtle.Turtle()
        racer.color(colour)
        racer.speed(5)
        racer.shape("turtle")
        racer.left(90)
        #racer.speed(random.randrange(1, 3, 0.2))
        racer.penup()
        racer.setpos(-WIDTH//2 + (i + 1) * spacingX, -200)
        racer.pendown()
        turtles.append(racer)
    
    return turtles

def printGO():
    text = turtle.Turtle()
    text.write("GO!!", font=("Ariel", 50, "bold"), align="center")
    time.sleep(1)
    text.clear()
    
def displayWinner(winnerColour):
    text = turtle.Turtle()
    text.write(f"Turtle {winnerColour} WON!", align="center", font=("Ariel", 50, "bold"))
     
racers = getNumOfRacers()
turtles = createTurtles(racers)
initTurtle()
winner = race(turtles)
displayWinner(winner)

turtle.done()