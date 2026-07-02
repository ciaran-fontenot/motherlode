import pygame
from circleshape import CircleShape

class PizzaSlice(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, position: pygame.Vector2, radius: float, rotation: float) -> None:
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position = position
        self.radius = radius
        self.rotation = rotation
        self.cast_time = 2
        self.max_cast_time = 2

    def triangle(self) -> list[pygame.Vector2]:
        height = pygame.Vector2(0, 1).rotate(self.rotation)
        width = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position
        b = self.position + height * self.radius + width
        c = self.position + height * self.radius - width
        return [a, b, c]

    def draw(self, screen: pygame.Surface):
        progress = 1 - (self.cast_time / self.max_cast_time)
        progress = max(0, min(1, progress))

        alpha = int(255 * progress)

        overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)

        pygame.draw.polygon(
            overlay,
            (255, 0, 0, alpha),
            self.triangle()
        )

        screen.blit(overlay, (0, 0))

    def update(self, dt):
        if self.cast_time <= 0:
            self.kill()
            return

        self.cast_time -= dt

    def collides_with_circle(self, other: CircleShape):
        a, b, c = self.triangle()
        if self.cast_time > 0:
            return False
        if point_in_triangle(other.position, a, b, c):
            return True
        if distance_to_segment(other.position, a, b) < other.radius:
            return True
        if distance_to_segment(other.position, a, c) < other.radius:
            return True
        if distance_to_segment(other.position, b, c) < other.radius:
            return True
        return False



# Helpers

def point_in_triangle(
p: pygame.Vector2,
a: pygame.Vector2,
b: pygame.Vector2,
c: pygame.Vector2,
) -> bool:
    def sign(p1, p2, p3):
        return (
            (p1.x - p3.x) * (p2.y - p3.y)
            - (p2.x - p3.x) * (p1.y - p3.y)
        )

    d1 = sign(p, a, b)
    d2 = sign(p, b, c)
    d3 = sign(p, c, a)

    has_neg = d1 < 0 or d2 < 0 or d3 < 0
    has_pos = d1 > 0 or d2 > 0 or d3 > 0

    return not (has_neg and has_pos)


def distance_to_segment(
    p: pygame.Vector2,
    a: pygame.Vector2,
    b: pygame.Vector2,
) -> float:
    ab = b - a

    if ab.length_squared() == 0:
        return p.distance_to(a)

    t = (p - a).dot(ab) / ab.length_squared()
    t = max(0, min(1, t))

    closest = a + ab * t
    return p.distance_to(closest)
