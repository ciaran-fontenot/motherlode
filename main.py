import pygame
from logger import log_state, log_event
from constants import ROCK_CHASER_ATTACK_COOLDOWN, SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from rock_man import Rock_Man
from rock_chaser import Chaser_Man
from pizza import PizzaSlice
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    heartbeat = pygame.mixer.music.load("heartbeat.mp3")
    pygame.mixer.music.play(-1)
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0.0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    pizzas = pygame.sprite.Group()
    rock_chaser = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)
    Rock_Man.containers = (drawable, updatable)
    PizzaSlice.containers = (pizzas, updatable)
    Chaser_Man.containers = (updatable, drawable, rock_chaser)

    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/1.3)
    rock_man = Rock_Man(SCREEN_WIDTH/2, SCREEN_HEIGHT/2, player)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        if len(rock_chaser) == 0:
            rock_man.chaser_exists = False

        updatable.update(dt)
        for asteroid in asteroids:
            collision = asteroid.collides_with(player)
            if collision:
                log_event("player_hit")
                player.get_hit()
            for shot in shots:
                collision = asteroid.collides_with(shot)
                if collision:
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        for chaser in rock_chaser:
            if chaser.collides_with(player) and (chaser.cooldown < 0):
                log_event("player_chaser_hit")
                player.get_hit()
                chaser.cooldown = ROCK_CHASER_ATTACK_COOLDOWN
            for shot in shots:
                if chaser.collides_with(shot):
                    log_event("chaser_shot")
                    chaser.get_hit()
                    shot.kill()

        for shot in shots:
            if rock_man.collides_with(shot):
                rock_man.get_shot()
                shot.kill()
        for pizza in pizzas:
            if pizza.collides_with_circle(player):
                log_event("player_hit_by_pizza")
                player.get_hit()
        screen.fill("black")
        for thing in pizzas:
            thing.draw(screen)
        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
