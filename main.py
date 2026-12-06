import pygame
from CONST import SCREEN_DIM, SCREEN_WIDTH, SCREEN_HEIGHT, screenIMG, convertImg, pcIMG, SmAlienIMG
screen = pygame.display.set_mode(SCREEN_DIM)
pygame.display.set_caption("ARSETEROIDS")
from space import Space
from player import Player
from aliens import SmAlien

#init
clock = pygame.time.Clock()
running = True
dt = 0.0
pygame.mixer.music.play(-1, 0.0)

#gameloop
convertImg(screenIMG)
field = Space()
pc = Player(pcIMG, screen)
testAlien = SmAlien((SCREEN_WIDTH/4), (SCREEN_HEIGHT/4), 60)
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
    screen.blit(screenIMG, (0,0))
    pc.draw(screen)
    testAlien.draw(screen)
    pc.update(dt)
    testAlien.update(dt)
    field.update(dt)
    pygame.display.flip()
    dt = clock.tick(60)/1000
pygame.quit()