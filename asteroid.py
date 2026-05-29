import pygame
from constants import *
from circleshape import CircleShape

class Asteroid(CircleShape):
    containers = () # Will be initialized in main.py

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        # Draw the asteroid using pygame.draw.circle
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        # Move the asteroid in a straight line at constant speed
        self.position += self.velocity * dt
