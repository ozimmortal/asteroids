from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS , ASTEROID_MAX_RADIUS 
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):
    
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)

    
    def draw(self ,screen ):
        pygame.draw.circle(screen , "white" , self.position , self.radius , LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20,50)
            v1 = self.velocity.rotate(random_angle)
            v2 = self.velocity.rotate(-random_angle)

            nr = self.radius - ASTEROID_MIN_RADIUS

            as1 = Asteroid(self.position.x,self.position.y,nr)
            as2 = Asteroid(self.position.x,self.position.y,nr)

            as1.velocity += v1 * 1.2
            as2.velocity += v2 * 1.2



