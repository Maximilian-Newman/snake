import turtle
import time
import random

SCALE = 40
SIZE = 10
FRAMERATE = 3
NUM_APPLES = 1



DELAY = 1 / FRAMERATE

lastKey = ""
apples = []

turtle.hideturtle()
turtle.speed(0)
turtle.color("green")
turtle.fillcolor("light green")
turtle.penup()
turtle.goto(-SCALE*(SIZE+1)/2, SCALE*(SIZE+1)/2)
turtle.pendown()
turtle.begin_fill()
turtle.goto(SCALE*(SIZE+1)/2, SCALE*(SIZE+1)/2)
turtle.goto(SCALE*(SIZE+1)/2, -SCALE*(SIZE+1)/2)
turtle.goto(-SCALE*(SIZE+1)/2, -SCALE*(SIZE+1)/2)
turtle.goto(-SCALE*(SIZE+1)/2, SCALE*(SIZE+1)/2)
turtle.end_fill()
turtle.penup()

scoreT = turtle.Turtle()
scoreT.hideturtle()
scoreT.speed(0)
scoreT.penup()
scoreT.goto(0, 250)
scoreT.color("blue")

def showScore(score):
    scoreT.clear()
    scoreT.write("Score: " + str(score), align="center", font=("Arial", 20, "bold"))

class Snake:
    def __init__(self):
        self.head = turtle.Turtle()
        self.head.penup()
        self.head.color("blue")
        self.head.speed(0)
        self.head.turtlesize(SCALE/21, SCALE/21, SCALE/21)
        self.head.shape("square")

        self.body = []

    

    def normalMove(self, direction):
        for i in range(len(self.body)):
            if i == len(self.body)-1:
                self.body[i].goto(self.head.xcor(), self.head.ycor())
            else:
                self.body[i].goto(self.body[i+1].xcor(), self.body[i+1].ycor())

        if direction == "right":
            self.head.goto(self.head.xcor() + SCALE, self.head.ycor())
        elif direction == "left":
            self.head.goto(self.head.xcor() - SCALE, self.head.ycor())
        elif direction == "up":
            self.head.goto(self.head.xcor(), self.head.ycor() + SCALE)
        elif direction == "down":
            self.head.goto(self.head.xcor(), self.head.ycor() - SCALE)

    def eatMove(self, direction):
        turt = turtle.Turtle()
        turt.speed(0)
        turt.shape("square")
        turt.turtlesize(SCALE/21, SCALE/21, SCALE/21)
        turt.color("gray")
        turt.penup()
        turt.goto(self.head.xcor(), self.head.ycor())

        self.body.append(turt)
        
        if direction == "right":
            self.head.goto(self.head.xcor() + SCALE, self.head.ycor())
        elif direction == "left":
            self.head.goto(self.head.xcor() - SCALE, self.head.ycor())
        elif direction == "up":
            self.head.goto(self.head.xcor(), self.head.ycor() + SCALE)
        elif direction == "down":
            self.head.goto(self.head.xcor(), self.head.ycor() - SCALE)


snake = Snake()


def locationIsApple(x, y):
    for i in range(len(apples)):
        apple = apples[i]
        if [apple.xcor(), apple.ycor()] == [x, y]:
            return i

    return None

def locationIsBody(x, y):
    for tile in snake.body:
        if [tile.xcor(), tile.ycor()] == [x, y]:
            return True

    return False

def locationIsWall(x, y):
    if x > SCALE*SIZE/2 or x < -SCALE*SIZE/2 or y > SCALE*SIZE/2 or y < -SCALE*SIZE/2:
        return True
    return False


def up():
    global lastKey
    lastKey = "up"
def down():
    global lastKey
    lastKey = "down"
def right():
    global lastKey
    lastKey = "right"
def left():
    global lastKey
    lastKey = "left"

screen = turtle.Screen()
screen.title("Maximilian Snake Game")
screen.listen()

screen.onkey(up, "Up")
screen.onkey(down, "Down")
screen.onkey(right, "Right")
screen.onkey(left, "Left")




while True:

    score = 0
    showScore(0)
    
    for i in range(NUM_APPLES):
        valid = False
        while valid == False:
            x = random.randint(SIZE/-2, SIZE/2)
            y = random.randint(SIZE/-2, SIZE/2)

            x = x*SCALE
            y = y*SCALE

            valid = True

            if locationIsApple(x, y) != None:
                valid == False
            
            
            if [x, y] == [0, 0]: # on head
                valid = False

        turt = turtle.Turtle()
        turt.speed(0)
        turt.penup()
        turt.shape("circle")
        turt.hideturtle()
        turt.goto(x, y)
        turt.dot(SCALE, "red")
        apples.append(turt)

    turtle.forward(0)
    while lastKey == "":
        turtle.forward(0) # operate keyboard handlers
    direction = lastKey
    lastKey = ""

    sentErrorMSG = False
    
    playing = True
    nextFrame = time.time() + DELAY

    while playing:
        while nextFrame > time.time():
            turtle.forward(0) # operate keyboard handlers

        nextFrame += DELAY
        
        if nextFrame < time.time(): # is 2 frames behind
            if sentErrorMSG == False:
                print("Error: the desired framerate can not be obtained, the game is running as fast as it can")
                sentErrorMSG = True

        if lastKey == "up" and direction in ["right", "left"]:
            direction = "up"
        if lastKey == "down" and direction in ["right", "left"]:
            direction = "down"
        if lastKey == "right" and direction in ["up", "down"]:
            direction = "right"
        if lastKey == "left" and direction in ["up", "down"]:
            direction = "left"

        nextCor = [0, 0]
        if direction == "right":
            nextCor = [snake.head.xcor() + SCALE, snake.head.ycor()]
        elif direction == "left":
            nextCor = [snake.head.xcor() - SCALE, snake.head.ycor()]
        elif direction == "up":
            nextCor = [snake.head.xcor(), snake.head.ycor() + SCALE]
        elif direction == "down":
            nextCor = [snake.head.xcor(), snake.head.ycor() - SCALE]

        appleIndex = locationIsApple(nextCor[0], nextCor[1])
        if appleIndex != None: # eating apple

            score += 1
            showScore(score)
            
            snake.eatMove(direction)
            apples[appleIndex].clear()
            valid = False
            while valid == False: # find a new location for the apple
                x = random.randint(SIZE/-2, SIZE/2)
                y = random.randint(SIZE/-2, SIZE/2)

                x = x*SCALE
                y = y*SCALE

                valid = True
                if locationIsApple(x, y) != None:
                    valid == False
                if locationIsBody(x, y): # on head
                    valid = False
                if [snake.head.xcor(), snake.head.xcor()] == [x, y]:
                    valid = False

            apples[appleIndex].goto(x, y)
            apples[appleIndex].dot(SCALE, "red") # place new apple

        elif locationIsBody(nextCor[0], nextCor[1]):
            print("Game over")
            playing = False

        elif locationIsWall(nextCor[0], nextCor[1]):
            print("Game over")
            playing = False
        else:
            snake.normalMove(direction)

    input("press enter on this window to restart Snake")

    for apple in apples:
        apple.clear()
    
    apples = []

    snake.head.hideturtle()
    for turt in snake.body:
        turt.hideturtle()
    
    snake = Snake()
    direction = ""
    lastKey = ""

