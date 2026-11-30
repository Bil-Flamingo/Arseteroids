import pygame
from CONST import SCREEN_DIM
from player import Player

#init
pygame.init()
screen = pygame.display.set_mode(SCREEN_DIM)
pygame.display.set_caption("blitting")
clock = pygame.time.Clock()
running = True
dt = 0.0
#images
screen_img = pygame.image.load("art/screen-art.png").convert()
pc_img = pygame.image.load("art/pc-art.png").convert_alpha()
#sounds
pygame.mixer.music.load("audio/bg_music.wav")
pygame.mixer.music.play(-1, 0.0)
#gameloop
pc = Player(pc_img, screen)
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
    screen.blit(screen_img, (0,0))
    pc.draw(screen)
    pc.update(dt)
    pygame.display.flip()
    dt = clock.tick(60)/1000
pygame.quit()