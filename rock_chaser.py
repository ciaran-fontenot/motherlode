from circleshape import CircleShape
from constants import *
from pizza import PizzaSlice
import pygame
import random

class Chaser_Man(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, ROCK_CHASER_RADIUS)
        self.image: pygame.Surface = pygame.image.load('rock_chaser.png').convert_alpha()
        self.rotation = 0
        self.image_position: pygame.Vector2 = self.position - pygame.Vector2(self.image.get_width() / 2, self.image.get_height() / 2)

    def draw(self, screen: pygame.Surface):
        rotated_image = pygame.transform.rotate(self.image, -self.rotation)
        rotated_rect = rotated_image.get_rect(center=self.position)
        screen.blit(rotated_image, rotated_rect)

    def update(self, dt):
        if self.cooldown < 0:
            if self.num_casts == 0:
                self.pizza_time()
                self.cooldown = ROCK_MAN_COOLDOWN
                return
            self.rotation = random.uniform(90, 360)
            self.pizza_time()
            self.cooldown = ROCK_MAN_COOLDOWN
            return
        self.cooldown -= dt

    def pizza_time(self) -> None:
        pizza = PizzaSlice(self.position, 1000, self.rotation)
        self.num_casts += 1
