import pygame
from CONST import SCREEN_WIDTH, SCREEN_HEIGHT, pcIMG, thrustSOUND, convertImg


class Player:
    def __init__(self, pcIMG, screen: pygame.Surface):
        self.x = screen.get_width() / 2
        self.y = screen.get_height() / 2
        self.img = convertImg(pcIMG)
        self.rot = 0
        self.vel = pygame.Vector2(0, 0)
        self.rotated = pygame.transform.rotate(self.img, self.rot)
        self.rect = self.rotated.get_rect(center=(self.x, self.y))
        self.soundThrust = thrustSOUND
        #self.soundShoot = shootSOUND

    def draw(self, screen):
        screen.blit(self.rotated, self.rect)

    def update(self, dt):
        keys = pygame.key.get_pressed()
        thrustSOUND.set_volume(.1)
        if keys[pygame.K_w] and self.y > 0:
            self.y -= 300 * dt
            self.soundThrust.play()
        if keys[pygame.K_s] and self.y < SCREEN_HEIGHT - 44:
            self.y += 300 * dt
            self.soundThrust.play()
        if keys[pygame.K_a] and self.x > 0:
            self.x -= 300 * dt
            self.soundThrust.play()
        if keys[pygame.K_d] and self.x < SCREEN_WIDTH - 44:
            self.x += 300 * dt
            self.soundThrust.play()
        self.rect.center = (self.x, self.y)

#class shot
