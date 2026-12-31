import pygame
import random
from CONST import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_CENTER, SmAlienIMG, convertImg

#death_sound.set_volume(.1)

class Alien:
    def __init__(self, x, y,):
        self.x = x
        self.y = y
        self.pos = pygame.Vector2(self.x, self.y)
        self.rot = random.uniform(1, 119)
        self.dir = pygame.Vector2(1, 0).rotate(self.rot)
        self.speed = random.uniform(60, 360)
        self.vel = self.dir * self.speed

class SmAlien(Alien):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.img = convertImg(SmAlienIMG)
        self.rotated = pygame.transform.rotate(self.img, self.rot)
        self.rect = self.rotated.get_rect(center=(self.x, self.y))
        self.size = 40

    def draw(self, screen):
        screen.blit(self.rotated, self.rect)

    def update(self, dt):
        if self.pos.x < 40:
            self.pos.x = 40
            self.vel.x *= -1
        elif self.pos.x > 1240:
            self.pos.x = 1240
            self.vel.x *= -1
        if self.pos.y < 40:
            self.pos.y = 40
            self.vel.y *= -1
        elif self.pos.y > 700:
            self.pos.y = 700
            self.vel.y *= -1
        #just realised they dont need rotation because they dont spn or face different directions.
        self.pos += (self.vel * dt)
        self.rect = self.rotated.get_rect(center=(self.pos))

    def collides(self, other):
        dist = self.pos.distance_to(other.pos)
        combSize = self.size + other.size
        if dist <= combSize:
            return True
        else:
            return False

class MdAlien(Alien):
    def __init__(self, SmAlien_img, x, y):
        super().__init__(x, y)
        self.img = SmAlienIMG

class BgAlien(Alien):
    def __init__(self, SmAlien_img, x, y):
        super().__init__(x, y)
        self.img = SmAlienIMG

    #def split(self):
        #self.kill()
        #spawn MdAlien
        #spawn SmAlien
