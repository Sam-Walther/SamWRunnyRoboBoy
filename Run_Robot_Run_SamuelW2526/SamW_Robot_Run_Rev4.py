#   a115_robot_maze.py
import turtle as trtl
import time
import random as ran
# ----- maze and turtle config variables
screen_h = 400
screen_w = 420
startx = -100
starty = -100
turtle_scale = 1.5
mazenum = 4
# lists for block and goal collison
blocks = []
goals = []
# perma font for the text at the top
permafont = ("MS Sans Serif", 20, "normal")

# checks for bad movements


def collisions():
    # checks to see if the robot is trying to interact with a block
    for singleBlock in blocks:
        if robot.distance(singleBlock) < 20:
            print("nope thats a wall")
            # changes pen color to black for a second to erase the line visually
            robot.pencolor("black")

            return True
        # checks if robot is goin out of bounds
    if robot.ycor() > 101 or robot.ycor() < -101 or robot.xcor() > 101 or robot.xcor() < -101:
        print("thou shall not fall into the void")
        robot.pencolor("white")  # removes line visually as well
        return True
    # checks if you collided with any of the goals in da list
    for goal in goals:
        if robot.distance(goal) < 20:
            print("target get!")
            goal.hideturtle()
            goals.remove(goal)  # removes that specific goal
            # visually removes it cus its stamped in
            if len(goals) == 0:  # <-- makes you go to a new level once all the goals are collected
                reset()

# creates an obstacle wall

# spawns in a wall at the desired coordinates when spawning in a new level


def wall(x, y):
    block = trtl.Turtle(shape="square")
    # the resize and shapesize are just a weirder way of changing the size of the turtle
    block.resizemode("user")
    block.shapesize(2, 2, 10)
    block.teleport(x, y)
    block.color("black")
    blocks.append(block)
    print("block spawned")
    # appends it to the list of blocks for collision


# spawns in a target block at desired coordinates when spawning in a new level (many things similar to block)


def target(x, y):
    goal = trtl.Turtle(shape="square")
    goal.resizemode("user")
    goal.shapesize(2, 2, 10)
    goal.teleport(x, y)
    goal.color("gray50")
    goals.append(goal)
    print("goal spawned")

    # appends it to the secret list of goals


# spawns in all the blocks and targets for the mazes


def maze_maker(mazenumba):
    if mazenumba == 1:
        target(100, 100)
    if mazenumba == 2:
        for i in range(3):# a couple loops here and there just to make it less lines of code
            wall(-50*i, 100)
        wall(100, 100)
        wall(-50, 0)
        wall(0, 0)
        wall(-50, -50)
        wall(0, -50)
        wall(100, -50)
        wall(100, -100)
        target(0, 50)
    if mazenumba == 3:
        wall(-50,100)
        wall(0,100)
        target(100,100)
        wall(-100,50)
        wall(-100,0)
        target(0,0)
        wall(-100,0)
        wall(100,-50)
        wall(0,-100)
        wall(50.-100)
    if mazenumba == 4:
        target(-50,100)
        for i in range(4):
            wall(-100+(i*50),50)
        for i in range(3):
            wall(-50+(i*50),-50)
        target(100,-50)
        wall(50,-100)
                


# moves the robot you dunce
def move():
    # lowkey i forgot why the pen gets put down and then up (prolly shoulda commented this sooner lol)
    robot.pendown()
    robot.fd(10)
    robot.penup
    robot.fd(40)
    # checks for illegal movements
    if collisions():
        # changes the pen color back to dark orchid halfway through to make it look slightly less weird
        robot.bk(25)
        robot.pencolor("darkorchid")
        robot.bk(25)
        # a slightly futile attempt to stop you from just spamming past the wall
        time.sleep(0.1)
    print("going forward")

# turns the robot left and updates the heading to let you know


def turn_left():
    robot.speed(0)
    robot.lt(90)
    update_heading(robot.heading())
    robot.speed(2)
    print("turnin left")

# turns the robot right and updates the heading to let you know


def turn_right():
    robot.speed(0)
    robot.rt(90)
    update_heading(robot.heading())
    robot.speed(2)
    print("turning right")

# makes ya go backwards, basically the same as forwards but with the bk instead


def backward():
    robot.pendown()
    robot.bk(10)
    robot.penup
    robot.bk(40)
    # checks for illegal movements
    if collisions():
        robot.fd(25)
        robot.pencolor("darkorchid")
        robot.fd(25)
        time.sleep(0.1)
    print("goin backwarsd")

# updates the heading dynamically based off of heading position so you know where ur facing
# cus the robot doesn't visually change when you rotate him


def update_heading(heading):
    if heading == 90:
        robo_heading.clear()
        robo_heading.write("Robot facing upwards", font=permafont)
    elif heading == 0:
        robo_heading.clear()
        robo_heading.write("Robot facing to da right", font=permafont)
    elif heading == 180:
        robo_heading.clear()
        robo_heading.write("Robot facing to da left", font=permafont)
    else:
        robo_heading.clear()
        robo_heading.write("Robot facing downwards", font=permafont)

# resets the level once you got all the goals


def reset():
    global blocks
    global mazenum  # ignore this global pretty pease ;[
    print("level completed!")
    robo_heading.clear()
    robo_heading.write("Level completed! loading...", font=permafont)
    time.sleep(3)  # fake loading time lol
    # basically the rest of this just does what the init does and randomizes the mazenumber so u go to a random one
    for x in blocks:
        x.hideturtle()
    print(blocks) # removes that specific goal
    # clears the block list cus otherwise like the blocks stay and stuff
    blocks = []
    robot.clear()
    robot.teleport(startx, starty)
    robot.setheading(90)
    update_heading(robot.heading())
    mazenum = ran.randint(1, 4)
    print(mazenum)
    wn.bgpic(f"maze{mazenum}.png")

    # starts up maze makey makey
    maze_maker(mazenum)

# setup functions


# ----- init screen
wn = trtl.Screen()
wn.setup(width=screen_w, height=screen_h)
robot_image = "robot.gif"
wn.addshape(robot_image)

# ----- init robot
robot = trtl.Turtle(shape=robot_image)
robot.hideturtle()
robot.color("darkorchid")
robot.pencolor("darkorchid")
robot.pensize(6)
robot.penup()
robot.setheading(90)
robot.turtlesize(turtle_scale, turtle_scale)
robot.goto(startx, starty)
robot.speed(2)
robot.showturtle()
# init background picture and collisions
wn.bgpic(f"maze{mazenum}.png")
maze_maker(mazenum)

# init heading display
robo_heading = trtl.Turtle()
robo_heading.hideturtle()
robo_heading.speed(0)
robo_heading.teleport(-wn.window_width()//2+10, wn.window_height()//2-50)
update_heading(robot.heading())

# bot movement
wn.onkeypress(move, "w")
wn.onkeypress(turn_left, "a")
wn.onkeypress(turn_right, "d")
wn.onkeypress(backward, "s")
wn.listen()


wn.mainloop()







#uhhh trade mark Sammy "Sigma Awesome" Waltuh 