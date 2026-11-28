import pygame as pg

from box import Box

class Sprite(Box):
    def __init__(self, x, y, width, height, surface):
        super().__init__(x, y, width, height)
        self.surface = pg.transform.scale(surface.convert(), (width, height))

    def draw(self, screen):
        screen.blit(self.surface, (self.x, self.y))

    def get_surface(self):
        return self.surface