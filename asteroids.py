import pygame
import random
from circleshape import CircleShape
from logger import log_state, log_event
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rand_ang = random.uniform(20,50)
            fir_ang = self.velocity.rotate(rand_ang)
            sec_ang = self.velocity.rotate(-rand_ang)
            childsize = self.radius - ASTEROID_MIN_RADIUS
            fir_child = Asteroid(self.position.x, self.position.y, childsize)
            sec_child = Asteroid(self.position.x, self.position.y, childsize)
            fir_child.velocity = fir_ang * 1.2
            sec_child.velocity = sec_ang * 1.2

