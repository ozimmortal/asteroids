
from constants import *
from logger import log_state , log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import pygame
import sys



def main():

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    fps =pygame.time.Clock()
    dt = 0
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids , updatable , drawable)
    AsteroidField.containers = (updatable)

    asteroid_field = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots,drawable,updatable)



    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")

        
        
        dt = fps.tick(120) / 1000
        updatable.update(dt)

        for at in asteroids:
            if at.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()

            for st in shots:
                if at.collides_with(st):
                    log_event("asteroid_shot")
                    st.kill()
                    at.split()
                    break

        for d in drawable:
            d.draw(screen)
        pygame.display.flip()

    # print(f"Starting Asteroids with pygame version: {pygame.ver}")
    # print(f"Screen width: {SCREEN_WIDTH}")
    # print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()