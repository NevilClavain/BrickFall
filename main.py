import pygame as pg
import os
import sys
import pygame

from sprite import Sprite

# constantes

GREEN = (0, 255, 0)

#dimensions fenetre
WIDTH, HEIGHT = 1000, 700

FPS = 60

pg.init()

screen = pg.display.set_mode((WIDTH, HEIGHT))

# Police
font = pygame.font.SysFont("Arial", 18)

# timing
clock = pygame.time.Clock()

#dimension raquette joueur
racket_width, racket_height = 135, 35

#position de depart raquette joueur
racket_x = 500
racket_y = 600


try:

    # creation fond
    background = pygame.image.load("resources/3d-fantasy-scene.jpg")
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))

    # creation raquette joueur
    racket_sprite_2 = Sprite(racket_x, racket_y, racket_width, racket_height, pg.image.load("resources/racket.bmp"))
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

    clock.tick(FPS)

    screen.blit(background, (0, 0))

    racket_sprite_2.draw(screen)

    real_fps = clock.get_fps()
    fps_text = font.render(f"FPS : {real_fps:.1f}", True, (255, 255, 255))
    screen.blit(fps_text, (10, 10))


    pg.display.flip()

pg.quit()

