import pygame as pg
import os
import sys
import pygame



pg.init()
#fenetre
WIDTH, HEIGHT = 1000, 700
screen = pg.display.set_mode((WIDTH, HEIGHT))


#fond
try:
    background = pygame.image.load("resources/3d-fantasy-scene.jpg")
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))
except pygame.error as e:
  pygame.quit()
  sys.exit()

running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    keys = pg.key.get_pressed()
    if keys[pg.K_ESCAPE]:
        running = False

    screen.blit(background, (0, 0))
    pg.display.flip()

pg.quit()

