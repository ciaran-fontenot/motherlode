from circleshape import CircleShape
from constants import *
import pygame

class Rock_Man(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, ROCK_MAN_RADIUS)
        self.image: pygame.Surface = pygame.image.load('rock_man.png').convert_alpha()
        self.rotation = 0
        self.image_position: pygame.Vector2 = self.position - pygame.Vector2(self.image.get_width() / 2, self.image.get_height() / 2)

    def draw(self, screen: pygame.Surface):
        rotated_image = pygame.transform.rotate(self.image, self.rotation)
        screen.blit(rotated_image, self.image_position)

    def update(self, dt):
        pass
