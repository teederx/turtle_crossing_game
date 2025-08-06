import random
from turtle import Screen
import time

from car_manager import CarManager
from player import Player
from scoreboard import Scoreboard

screen = Screen()
screen.setup(height=600, width= 600)
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()


screen.listen()
screen.onkey(key='Up', fun= player.move)

def is_collision(my_player, colliding_car):
    # Player size (Turtle default size = 20px)
    player_half_width = 10
    player_half_height = 10

    # Car size (20px default × stretch factors)
    car_half_width = (20 * 2) / 2
    car_half_height = (20 * 1) / 2

    # Get centers
    px, py = my_player.xcor(), my_player.ycor()
    cx, cy = colliding_car.xcor(), colliding_car.ycor()

    # Check overlap
    return (abs(px - cx) < (player_half_width + car_half_width) and
            abs(py - cy) < (player_half_height + car_half_height))

game_is_on = True

while game_is_on:
    time.sleep(0.1)

    if random.randint(1,6)== 2:
        car_manager.create_car()

    car_manager.move_cars()

    for car in car_manager.cars:
        if is_collision(player, car):
            scoreboard.game_over()
            game_is_on = False

    if player.at_finish_line():
        scoreboard.increment()
        car_manager.level_up()
        player.reset_position()

    screen.update()



screen.exitonclick()