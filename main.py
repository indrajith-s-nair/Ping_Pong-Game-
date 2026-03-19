from turtle import Turtle,Screen
from pad1 import first_pad
from pad2 import second_pad
from ball import ball
from scoreboard import Score_board
import random
import time
def forwards():
    if pads.ycor()<250:
        pads.forward(30)
def backwards():
    if pads.ycor()>-245:
        pads.back(30)
def forwards2():
    if pads2.ycor()<250:
        pads2.forward(30)
def backwards2():
    if pads2.ycor()>-245:
        pads2.back(30)
screen=Screen()
screen.setup(600,600)
screen.bgcolor("black")
pads=first_pad()
pads.pad1()
pads2=second_pad()
pads2.pad2()
screen.listen()
screen.onkey(forwards,'w')
screen.onkey(forwards2,"Up")
screen.onkey(backwards2,"Down")
screen.onkey(backwards,'s')
scores1=0
scores2=0
score1=Score_board()
score2=Score_board()
score1.score_board(-250,260,scores2)
score2.score_board(+250,260,scores1)
ball1=ball()
while True:
    ball1.forward(5)
    if -240 < ball1.xcor() < -220 and abs(ball1.ycor() - pads.ycor()) < 50 and 90 < ball1.heading() < 270:
        ball1.setheading(random.choice([random.randint(300, 360), random.randint(0, 60)]))
    if 220 < ball1.xcor() < 240 and abs(ball1.ycor() - pads2.ycor()) < 50 and (ball1.heading() < 90 or ball1.heading() > 270):
        ball1.setheading(random.randint(120, 240))
    if ball1.ycor()>295:
        ball1.setheading(random.randint(200, 340))
    if ball1.ycor()<-295:
        ball1.setheading(random.randint(20, 160))
    if ball1.xcor()>340 or ball1.xcor()<-340:
        if ball1.xcor()>340:
            scores2=scores2+1
            score1.score_board(-250,260,scores2)
            ball1.goto(0,0)
            time.sleep(1)
        if ball1.xcor()<-340:
            scores1=scores1+1
            score2.score_board(+250,260,scores1)
            ball1.goto(0,0)
            time.sleep(1)

screen.exitonclick()