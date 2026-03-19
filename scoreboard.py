from turtle import Turtle
import random
class Score_board(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("blue")
    def score_board(self,x,y,score):
        self.goto(x,y)
        self.clear()
        self.write(f"Score is : {score}",align="center",font=("Arial",16,"bold"))
    
