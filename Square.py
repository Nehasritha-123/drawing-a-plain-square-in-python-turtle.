import turtle   #importing library
turtle.Screen().bgcolor("green")
turtle.Screen().setup(400, 400)

square = turtle.Turtle()    #Defined variable

num_sides = 4
side_length = 80
angle = 360.0 / num_sides 

#iterate loop for each number of side
for i in range(num_sides):
    square.forward(side_length)
    square.right(angle)

turtle.done()