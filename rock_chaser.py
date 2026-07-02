import pygame
from circleshape import CircleShape
from constants import *

class Rock_Chaser(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, ROCK_CHASER_RADIUS)

