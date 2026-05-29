import pygame
from constants import *
from circleshape import CircleShape

class Shot(CircleShape):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float) -> None:
        # Initialize with the standard shot radius from constants
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen: pygame.Surface) -> None:
        # Draws the shot as a filled circle on the screen.
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt: float) -> None:
        # Moves the shot forward based on its velocity and dt.
        self.position += self.velocity * dt
