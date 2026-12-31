import pygame
pygame.init()
#constants
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_DIM = (SCREEN_WIDTH, SCREEN_HEIGHT)
SCREEN_CENTER = (SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
BASICSIZE = 40
LINE_WIDTH = 2
PC_SHOOT_COOLDOWN = 0.3
PC_SHOOT_SPEED = 500
PC_TURNSPEED = 300
PC_SPEED = 200
SHOT_RAD = 5
SPAWNRATE = 6.0
ONSCREEN = []
SHOTS = []
#images
screenIMG = pygame.image.load("art/screen-art.png")
pcIMG = pygame.image.load("art/pc-art.png")
SmAlienIMG = pygame.image.load("art/SmAlien-art.png")
shotIMG = pygame.image.load("art/shot-art.png")
#audio
pygame.mixer.music.load("audio/bg_music.wav")
thrustSOUND = pygame.mixer.Sound("audio/thrust.wav")
#death_sound = pygame.mixer.Sound("audio/[alien_death.wav]")
#functions
def convertImg(loadedImg):
    convertedImg = loadedImg.convert_alpha()
    return convertedImg

from aliens import SmAlien, MdAlien, BgAlien
ALIENS = [SmAlien, MdAlien, BgAlien]