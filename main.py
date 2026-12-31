import pygame, sys
from CONST import SCREEN_DIM, SCREEN_WIDTH, SCREEN_HEIGHT, screenIMG, convertImg, pcIMG, SmAlienIMG, ONSCREEN, SHOTS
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
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
    #update
    pc.update(dt)
    field.update(dt)
    if len(ONSCREEN) > 0:
         for a in ONSCREEN:
            a.update(dt)
    if len(SHOTS) > 0:
        for s in SHOTS:
            s.update(dt)
    #collisions
    for a in ONSCREEN:
        if a.collides(pc):
            sys.exit()
    for a in ONSCREEN:
        for s in SHOTS:
            if s.collides(a):
                a.kill()
                s.kill()
    #draw
    screen.blit(screenIMG, (0,0))
    pc.draw(screen)
    pygame.draw.rect(screen, "RED", pc.rect, 1)
    if len(ONSCREEN) > 0:
        for a in ONSCREEN:
            a.draw(screen)
    if len(SHOTS) > 0:
        for s in SHOTS:
            s.draw(screen)
    pygame.display.flip()
    dt = clock.tick(60)/1000
pygame.quit()