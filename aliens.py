import pygame
from CONST import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_CENTER, SmAlienIMG, convertImg

#death_sound.set_volume(.1)

class Alien:
    def __init__(self, x, y, speed):
        self.x = x
        self.y = y
        self.pos = pygame.Vector2(self.x, self.y)
        self.rot = 45
        self.dir = pygame.Vector2(1, 0).rotate(self.rot)
        self.speed = speed
        self.vel = self.dir * self.speed

class SmAlien(Alien):
    def __init__(self, x, y, speed):
        super().__init__(x, y, speed)
        self.img = convertImg(SmAlienIMG)
        self.rotated = pygame.transform.rotate(self.img, self.rot)
        self.rect = self.rotated.get_rect(center=(self.x, self.y))

    def draw(self, screen):
        screen.blit(self.rotated, self.rect)

    def update(self, dt):
        self.pos += (self.vel * dt)
        self.rect = self.rotated.get_rect(center=(self.pos))

class MdAlien(Alien):
    def __init__(self, SmAlien_img, x, y, speed):
        super().__init__(x, y, speed)
        self.img = SmAlienIMG

class BgAlien(Alien):
    def __init__(self, SmAlien_img, x, y, speed):
        super().__init__(x, y, speed)
        self.img = SmAlienIMG

    #def split(self):
        #self.kill()
        #spawn MdAlien
        #spawn SmAlien
