from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        self.score = 0
        super().__init__()
        self.goto(0, 270)
        self.color("white")
        self.update_score()
        self.hideturtle()

    def update_score(self):
        self.write(f"Score:{self.score}", False, "center", ("Arial", 18, "normal"))
    def increase_score(self):
        self.score+=1
        self.clear()
        self.update_score()

    def game_over(self):
        self.goto(0, 0)
        self.write(f"Game Over.", False, "center", ("Arial", 18, "normal"))


