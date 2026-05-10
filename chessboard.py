#importing turtle

import turtle
#create screen object
sc = turtle.Screen()

#create turtle object
pen = turtle.Turtle()

#method to draw square
def draw():
    for i in range(4):
        pen.forward(30)
        pen.left(90)

    pen.forward(30)

#DRIVER CODE
if __name__ == "__main__" :
    #set screen
    sc.setup(600, 600)

    #setup turtle object speed 
    pen.speed(100)

    #loops for board
    for i in range(8):
        #not ready to draw
        pen.up()

        #set position for every row
        pen.setpos(0, 30 * i)
        #ready to draw
        pen.down()
        #row
        for j in range(8):
            #condition for alternative color
            if (i + j)%2 == 0:
                col ='black'
            else:
                col ='white'
            #fill wit given color
            pen.fillcolor(col)

            #start filling wit color
            pen.begin_fill()

            #call method
            draw()

            #stop filling
            pen.end_fill()

    #hide the turtle
    pen.hideturtle()
