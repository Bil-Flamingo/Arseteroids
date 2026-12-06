import pygame
import random
from collections.abc import Callable
from CONST import SCREEN_WIDTH, SCREEN_HEIGHT, ALIENS, SPAWNRATE
from aliens import SmAlien

Edge = tuple[pygame.Vector2, Callable[[float], pygame.Vector2]]
class Space(pygame.sprite.Sprite):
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
        self.timer = 0.0

    def chooseClass(self):
        #chosenClass = random.choice(ALIENS)
        chosenClass = SmAlien
        return chosenClass

    def spawn(self):
        spawnX = random.uniform(1, 1279)
        spawnY = random.uniform(1, 719)
        spawnSPEED = random.uniform(60, 360)
        spawnCLASS = self.chooseClass()
        newAlien = spawnCLASS(spawnX, spawnY, spawnSPEED)
        # append to spawned aliens list

    def update(self, dt):
        self.timer += dt
        if self.timer > SPAWNRATE:
            self.timer = 0.0
            self.spawn()
