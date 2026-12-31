import pygame
import math
from CONST import SCREEN_WIDTH, SCREEN_HEIGHT, pcIMG, thrustSOUND, convertImg, PC_SHOOT_COOLDOWN, SHOTS, shotIMG

class Player:
    def __init__(self, pcIMG, screen: pygame.Surface):
        self.x = screen.get_width() / 2
        self.y = screen.get_height() / 2
        self.pos = pygame.Vector2(self.x, self.y)
        self.img = convertImg(pcIMG)
        self.rot = 0
        self.vel = pygame.Vector2(200, 200)
        self.rotated = pygame.transform.rotate(self.img, self.rot)
        self.rect = self.rotated.get_rect(center=(self.x, self.y))
        self.turnSpeed = 300
        self.cos = math.cos(math.radians(self.rot + 90))
        self.sin = math.sin(math.radians(self.rot + 90))
        self.dir = (self.x + self.cos * 20, self.y - self.sin * 20)
        self.soundThrust = thrustSOUND
        self.shootCooldown = 0.0
        #self.soundShoot = shootSOUND
        self.size = 40

    def draw(self, screen):
        screen.blit(self.rotated, self.rect)

    def update(self, dt):
        keys = pygame.key.get_pressed()
        thrustSOUND.set_volume(.1)
        if keys[pygame.K_w] and self.y > 0:
            self.x += self.vel.x * dt
            self.y += self.vel.y * dt
            self.soundThrust.play()
        if keys[pygame.K_s] and self.y < SCREEN_HEIGHT - 44:
            self.x -= self.vel.x * dt
            self.y -= self.vel.y * dt
        if keys[pygame.K_a] and self.x > 0:
            self.rot += (self.turnSpeed * dt)
            self.rotated = pygame.transform.rotate(self.img, self.rot)
            self.rect = self.rotated.get_rect(center=(self.x,self.y))
        if keys[pygame.K_d] and self.x < SCREEN_WIDTH - 44:
            self.rot -= (self.turnSpeed * dt)
            self.rotated = pygame.transform.rotate(self.img, self.rot)
            self.rect = self.rotated.get_rect(center=(self.x,self.y))
        if keys[pygame.K_SPACE]:
            if self.shootCooldown <= PC_SHOOT_COOLDOWN:
                self.shootCooldown = max(0.0, self.shootCooldown - dt)
                self.shoot()

    def collides(self, other):
        dist = self.pos.distance_to(other.pos)
        combSize = self.size + other.size
        if dist <= combSize:
            return True
        else:
            return False

    def shoot(self):
        self.shootCooldown = PC_SHOOT_COOLDOWN
        dir = pygame.Vector2(0, -1).rotate(-self.rot)
        newShot = Shot(self.x, self.y, self.rot)
        newShot.vel = dir * 600
        SHOTS.append(newShot)

class Shot:
    def __init__(self, x, y, rot):
        self.x = x
        self.y = y
        self.pos = pygame.Vector2(self.x, self.y)
        self.vel = pygame.Vector2(0,1)
        self.rot = rot
        self.img = convertImg(shotIMG)
        self.rotated = pygame.transform.rotate(self.img, self.rot)
        self.rect = self.rotated.get_rect(center=(self.x, self.y))
        self.size = 4

    def draw(self, screen):
        screen.blit(self.rotated, self.rect)

    def update(self, dt):
        self.pos += self.vel * dt
        self.rect.center = self.pos.x, self.pos.y

    def collides(self, other):
        dist = self.pos.distance_to(other.pos)
        combSize = self.size + other.size
        if dist <= combSize:
            return True
        else:
            return False

