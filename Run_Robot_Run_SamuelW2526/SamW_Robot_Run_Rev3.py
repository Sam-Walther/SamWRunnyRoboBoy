#   a115_robot_maze.py
import turtle as trtl
import time
# ----- maze and turtle config variables
screen_h = 400
screen_w = 420
startx = -100
starty = -100
turtle_scale = 1.5
mazenum = 4
# ------ robot commands

# ---- end robot movement


def move():
    robot.pendown()
    robot.fd(10)
    robot.penup
    robot.fd(40)


def double_move():
    move()
    move()


def turn_left():
    robot.speed(0)
    robot.lt(90)
    robot.speed(2)


def turn_right():
    robot.speed(0)
    robot.rt(90)
    robot.speed(2)


def backward():
    robot.dot(10)
    robot.bk(50)


def reset():
    global mazenum
    time.sleep(3)
    robot.clear()
    robot.teleport(startx, starty)
    robot.setheading(90)

    if mazenum != 4:
        mazenum += 1
    else:
        mazenum = 1
    wn.bgpic(f"maze{mazenum}.png")
    maze_solver()


def maze_solver():
    global mazenum
    if mazenum == 1:
        for solve in range(2):
            for step in range(2):  # forward 3
                double_move()
            turn_right()
        reset()
    elif mazenum == 2:
        for step in range(3):
            move()
        turn_right()
        double_move()
        reset()
    elif mazenum == 3:
        turn_right()
        move()
        turn_left()
        double_move()
        turn_right()
        double_move()
        turn_left()
        double_move()
        turn_right()
        move()
        reset()
    else:
        double_move()
        turn_right()
        double_move()
        double_move()
        turn_right()
        move()
        for i in range(2):
            turn_right()
        for x in range(3):
            move()
        turn_left()
        for x in range(3):
            move()
        reset()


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



wn.bgpic(f"maze{mazenum}.png")

maze_solver()
# bot movement

wn.mainloop()
