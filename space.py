import pygame
import random
from CONST import SCREEN_WIDTH, SCREEN_HEIGHT, ALIENS
from aliens import SmAlien


Edge = tuple[pygame.Vector2, Callable[[float], pygame.Vector2]]


class AsteroidField(pygame.sprite.Sprite):
    edges: list[Edge] = [
        (
            pygame.Vector2(1, 0),
            lambda y: pygame.Vector2(-ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT),
        ),
        (
            pygame.Vector2(-1, 0),
            lambda y: pygame.Vector2(
                SCREEN_WIDTH + ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT
            ),
        ),
        (
            pygame.Vector2(0, 1),
            lambda x: pygame.Vector2(x * SCREEN_WIDTH, -ASTEROID_MAX_RADIUS),
        ),
        (
            pygame.Vector2(0, -1),
            lambda x: pygame.Vector2(
                x * SCREEN_WIDTH, SCREEN_HEIGHT + ASTEROID_MAX_RADIUS
            ),
        ),
    ]
    def __init__(self):
        self.x = SCREEN_WIDTH
        self.y = SCREEN_HEIGHT
        self.spawn_timer = 0.0

    def spawn(self,SmAlien_img, x, y, vel):
        alien_size = random.choice(ALIENS)
        newAlien = alien_size(SmAlien_img, x, y, vel)

