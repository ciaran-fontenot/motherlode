from circleshape import CircleShape
from shot import Shot
from constants import *
import pygame

pygame.mixer.init()
alarm = pygame.mixer.Sound("alarmbuzzer.ogg")
davood_1 = pygame.mixer.Sound("Davood 1.mp3")
davood_2 = pygame.mixer.Sound("Davood 2.mp3")
davood_3 = pygame.mixer.Sound("Davood 3.mp3")
davood_4 = pygame.mixer.Sound("Davood 4.mp3")

class Player(CircleShape):
    def __init__(self, x: float, y: float)-> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 180
        self.cooldown = 0
        self.blink_cooldown = 0
        self.lives = 4
        self.sound_playing = False
        self.sound_timer = 0
        self.get_hit_timer = 0
        # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    def draw(self, screen):
        color = ("black", "red", "orange", "yellow", "white")
        pygame.draw.polygon(screen, color[self.lives], self.triangle(), LINE_WIDTH)
    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED*dt
    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_e]:
            self.strafe_right(dt)
        if keys[pygame.K_q]:
            self.strafe_left(dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        if keys[pygame.K_f]:
            self.blink()
        if self.sound_playing:
            self.sound_timer -= dt
            self.play_sounds()

        self.cooldown -= dt
        self.blink_cooldown -= dt
        self.get_hit_timer -= dt

    def move(self, dt: float) -> None:
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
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

    def strafe_right(self, dt: float) -> None:
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation + 90)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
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

    def strafe_left(self, dt: float) -> None:
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation - 90)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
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

    def shoot(self) -> None:
        if self.cooldown > 0:
            return
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

    def blink(self) -> None:
        if self.blink_cooldown > 0:
            return
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_distance_vector = rotated_vector * BLINK_DISTANCE
        self.position += rotated_with_distance_vector
        self.blink_cooldown = 15

    def play_sounds(self) -> None:
        if self.sound_playing == False:
            self.sound_playing = True
            alarm.play()
            self.sound_timer = 0.5
            return
        if self.sound_timer < 0 and self.lives == 3:
            # davood_1.play()
            self.sound_playing = False
        if self.sound_timer < 0 and self.lives == 2:
            # davood_2.play()
            self.sound_playing = False
        if self.sound_timer < 0 and self.lives == 1:
            # davood_3.play()
            self.sound_playing = False
        if self.sound_timer < 0 and self.lives == 0:
            # davood_4.play()
            self.sound_playing = False
            self.kill()
            print("Game over!")




    def get_hit(self) -> None:
        if self.lives > 0 and self.get_hit_timer < 0:
            self.play_sounds()
            self.lives -= 1
            self.get_hit_timer = 1.5
