from circleshape import *; import pygame; from constants import *; 
from logger import log_event; import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += dt*self.velocity

    def split(self):
        self.kill()
        if self.radius > ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            first_asteroid_vector =self.velocity.rotate(random.uniform(20,50))
            second_asteroid_vector=pygame.Vector2(-first_asteroid_vector.x, first_asteroid_vector.y)
            asteroid_radius: float = self.radius - ASTEROID_MIN_RADIUS
            First_Asteroid= type(self)(self.position.x,self.position.y,asteroid_radius)
            Second_Asteroid=type(self)(self.position.x,self.position.y,asteroid_radius)
            First_Asteroid.velocity = first_asteroid_vector*1.2
            Second_Asteroid.velocity = second_asteroid_vector*1.2