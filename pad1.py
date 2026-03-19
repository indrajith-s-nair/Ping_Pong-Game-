from turtle import Turtle
class first_pad(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.left(90)
        self.shapesize(1,5)
        
    def pad1(self):
        self.hideturtle()
        self.penup()
        self.goto(-280,0)
        self.showturtle()
        
        