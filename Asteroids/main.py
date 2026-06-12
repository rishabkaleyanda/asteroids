import pygame
import sys
from player import *
from asteroid import *
from asteroidfield import *
from shot import *
from constants import *
from logger import log_state, log_event

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    
    dt = 0.0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)
    AsteroidField1 = AsteroidField()
    Player1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")        
        for thing in drawable:
            thing.draw(screen)
        updatable.update(dt)
        for thing in asteroids:
            if (thing.collides_with(Player1)):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for thing in asteroids:
            for thang in shots:
                if (thing.collides_with(thang)):
                    log_event("asteroid_shot")
                    thing.split()
                    thang.kill()

        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
