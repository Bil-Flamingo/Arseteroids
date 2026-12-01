import pygame
from CONST import SCREEN_DIM, SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from aliens import SmAlien

#init
pygame.init()
screen = pygame.display.set_mode(SCREEN_DIM)
pygame.display.set_caption("ARSETEROIDS")
clock = pygame.time.Clock()
running = True
dt = 0.0
#images
screen_img = pygame.image.load("art/screen-art.png").convert()
pc_img = pygame.image.load("art/pc-art.png").convert_alpha()
SmAlien_img = pygame.image.load("art/SmAlien-art.png").convert_alpha()
#MdAlien_img = pygame.image.load("art/MdAlien-art.png")
#BgAlien_art = pygame.image.load("art/BgAlien-art.png")
#sounds
pygame.mixer.music.load("audio/bg_music.wav")
pygame.mixer.music.play(-1, 0.0)
#death_sound = pygame.mixer.Sound("audio/[alien_death.wav]")
#death_sound.set_volume(.1)
#gameloop
pc = Player(pc_img, screen)
testAlien = SmAlien(SmAlien_img,(SCREEN_WIDTH/4),  (SCREEN_HEIGHT/4), pygame.Vector2(360, 180))
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
    screen.blit(screen_img, (0,0))
    pc.draw(screen)
    testAlien.draw(screen)
    pc.update(dt)
    testAlien.update(dt)
    pygame.display.flip()
    dt = clock.tick(60)/1000
pygame.quit()