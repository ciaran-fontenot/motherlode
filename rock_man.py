from circleshape import CircleShape
from constants import *
from pizza import PizzaSlice
from rock_chaser import Chaser_Man
from player import Player
import pygame
import random

class Rock_Man(CircleShape):
    def __init__(self, x: float, y: float, target: Player) -> None:
        super().__init__(x, y, ROCK_MAN_RADIUS)
        self.target = target
        self.image: pygame.Surface = pygame.image.load('rock_man.png').convert_alpha()
        self.rotation = 0
        self.image_position: pygame.Vector2 = self.position - pygame.Vector2(self.image.get_width() / 2, self.image.get_height() / 2)
        self.cooldown = 2
        self.chaser_cooldown = 5
        self.num_casts = 0
        self.chaser_exists = False
        self.health = ROCK_MAN_HEALTH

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

        if self.chaser_cooldown < 0 and not (self.chaser_exists):
            self.spawn_chaser()
            self.chaser_cooldown = CHASER_SPAWN_COOLDOWN
        self.chaser_cooldown -= dt

    def pizza_time(self) -> None:
        pizza = PizzaSlice(self.position, 1000, self.rotation)
        self.num_casts += 1

    def spawn_chaser(self) -> None:
        chaser = Chaser_Man(0, 0, self.target)
        self.chaser_exists = True

    def get_shot(self) -> None:
        self.health -= 1
        if self.health == 0:
            self.kill()
