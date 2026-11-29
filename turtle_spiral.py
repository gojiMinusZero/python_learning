import turtle
screen= turtle.Screen()
screen.bgcolor("red")
t=turtle.Turtle()
t.shape("turtle")
t.color("white")
t.pensize(3)
num_circles = 36 
angle = 360/num_circles

for i in range(num_circles):
    # Generate smooth rainbow colors
    hue = i / num_circles 
    # color = colorsys.hsv_to_rgb(hue, 1.0, 1.0) 
    t.pencolor("blue") 
    # Draw circle and rotate 
    t.circle(100) 
    t.left(angle)

t.hideturtle() 
# screen.exitonclick()
turtle.done()
