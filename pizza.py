import pygame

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
        self.cast_time = 3
        self.max_cast_time = 3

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
