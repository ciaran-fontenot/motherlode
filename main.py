import pygame
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from rock_man import Rock_Man
from pizza import PizzaSlice
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0.0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    pizzas = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)
    Rock_Man.containers = (drawable, updatable)
    PizzaSlice.containers = (pizzas, updatable)

    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/1.3)
    rock_man = Rock_Man(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for asteroid in asteroids:
            collision = asteroid.collides_with(player)
            if collision:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                collision = asteroid.collides_with(shot)
                if collision:
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        for pizza in pizzas:
            if pizza.collides_with_circle(player):
                log_event("player_hit_by_pizza")
                print("Game over!")
                sys.exit()
        screen.fill("black")
        for thing in pizzas:
            thing.draw(screen)
        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
