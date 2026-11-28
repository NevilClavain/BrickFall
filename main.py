import pygame as pg
import os
import sys
import pygame

from sprite import Sprite

GREEN = (0, 255, 0)

pg.init()

#dimensions fenetre
WIDTH, HEIGHT = 1000, 700
screen = pg.display.set_mode((WIDTH, HEIGHT))

#dimension raquette joueur
racket_width, racket_height = 135, 35

#position de depart raquette joueur
racket_x = 500
racket_y = 950




try:

    # creation fond
    background = pygame.image.load("resources/3d-fantasy-scene.jpg")
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))

    # creation raquette joueur
    racket_sprite_2 = Sprite(0, 0, racket_width, racket_height, pg.image.load("resources/racket.bmp"))
    racket_sprite_2.get_surface().set_colorkey(GREEN)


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

    racket_sprite_2.draw(screen)

    pg.display.flip()

pg.quit()

