import pygame
import random
from logger import log_event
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

    def split(self):
        """Destroys the current asteroid and spawns two smaller ones if large enough."""
        # 1. Immediately kill the current asteroid
        self.kill()

        # 2. If it is already a small asteroid, stop here
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # 3. Log the split event
        log_event("asteroid_split")

        # 4. Generate a random angle between 20 and 50 degrees
        random_angle = random.uniform(20, 50)

        # 5. Rotate the original velocity vector to make new paths
        velocity1 = self.velocity.rotate(random_angle)
        velocity2 = self.velocity.rotate(-random_angle)

        # 6. Compute the smaller radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # 7. Create two new Asteroid objects at the current position
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

        # 8. Assign faster velocities (scaled up by 1.2) to the new fragments
        asteroid1.velocity = velocity1 * 1.2
        asteroid2.velocity = velocity2 * 1.2
