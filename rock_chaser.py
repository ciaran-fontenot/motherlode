from circleshape import CircleShape
from constants import *
from pizza import PizzaSlice
from player import Player
import pygame
import random

class Chaser_Man(CircleShape):
    def __init__(self, x: float, y: float, chasee: Player) -> None:
        super().__init__(x, y, ROCK_CHASER_RADIUS)
        self.image: pygame.Surface = pygame.transform.scale_by(pygame.image.load('rock_chaser.png').convert_alpha(), 0.5)
        self.rotation = 0
        self.image_position: pygame.Vector2 = self.position - pygame.Vector2(self.image.get_width() / 2, self.image.get_height() / 2)
        self.chasee = chasee
        self.cooldown = ROCK_CHASER_ATTACK_COOLDOWN
        self.health = ROCK_CHASER_HEALTH

    def draw(self, screen: pygame.Surface):
        rotated_image = pygame.transform.rotate(self.image, -self.rotation)
        rotated_rect = rotated_image.get_rect(center=self.position)
        screen.blit(rotated_image, rotated_rect)

    def update(self, dt) -> None:
        self.move(dt)
        self.cooldown -= dt

    def find_player(self, other: Player) -> pygame.Vector2:
        direction_vector = other.position - self.position
        unit_vector = direction_vector.normalize()
        return unit_vector

    def move(self, dt: float) -> None:
        rotated_vector = self.find_player(self.chasee)
        rotated_with_speed_vector = rotated_vector * ROCK_CHASER_SPEED * dt
        new_position = self.position + rotated_with_speed_vector
        if new_position.x < 0:
            new_position.x = 0
        if new_position.x > SCREEN_WIDTH:
            new_position.x = SCREEN_WIDTH
        if new_position.y < 0:
            new_position.y = 0
        if new_position.y > SCREEN_HEIGHT:
            new_position.y = SCREEN_HEIGHT

        self.position = new_position

    def get_hit(self):
        self.health -= 1
        if self.health < 1:
            self.kill()


    def pizza_time(self) -> None:
        pizza = PizzaSlice(self.position, 1000, self.rotation)
        self.num_casts += 1
