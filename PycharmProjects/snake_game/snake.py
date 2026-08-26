from turtle import Screen, Turtle


STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)] #constant
MOVE_DISTANCE=20
UP =90
DOWN = 270
LEFT=180
RIGHT=0

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]


    def create_snake(self):
            for position in STARTING_POSITIONS:
                self.add_segment(position)


    def add_segment(self, position):
        self.square = Turtle("square")
        self.square.color("white")
        self.square.penup()
        self.square.goto(position)
        self.segments.append(self.square)

    def extend(self):
        self.add_segment(self.segments[-1].position())


    def move(self):
            for square_num in range(len(self.segments) - 1, 0, -1):
                new_x = self.segments[square_num - 1].xcor()
                new_y = self.segments[square_num - 1].ycor()
                self.segments[square_num].goto(new_x, new_y)
            self.segments[0].forward(MOVE_DISTANCE)
    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(90)
    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(270)
    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(0)
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(180)