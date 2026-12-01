import pygame
from CONST import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_CENTER

class Alien:
    def __init__(self, x, y, vel):
        self.x = x
        self.y = y
        self.pos = x, y
        self.rot = 0
        # previously: self.vel = pygame.Vector2(0, 0)
        self.vel = vel

    def update(self, dt):
        self.pos += (self.vel * dt)


class SmAlien(Alien):
    def __init__(self, SmAlien_img, x, y, vel):
        super().__init__(x, y, vel)
        self.img = SmAlien_img
        self.rotated = pygame.transform.rotate(self.img, self.rot)
        self.rect = self.rotated.get_rect(center=(self.x, self.y))

    def draw(self, screen):
        screen.blit(self.rotated, self.rect)


class MdAlien(Alien):
    def __init__(self, SmAlien_img, x, y, vel):
        super().__init__(x, y, vel)
        self.img = SmAlien_img
        self.rotated = pygame.transform.rotate(self.img, self.rot)
        self.rect = self.rotated.get_rect(center=(self.x, self.y))

    def draw(self, screen):
        screen.blit(self.rotated, self.rect)

class BgAlien(Alien):
    def __init__(self, SmAlien_img, x, y, vel):
        super().__init__(x, y, vel)
        self.img = SmAlien_img
        self.rotated = pygame.transform.rotate(self.img, self.rot)
        self.rect = self.rotated.get_rect(center=(self.x, self.y))

    def draw(self, screen):
        screen.blit(self.rotated, self.rect)

    #def split(self):
        #self.kill()
        #spawn MdAlien
        #spawn SmAlien
