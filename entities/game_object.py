import pygame
import settings

class GameObject:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = pygame.Rect(x, y, width, height)
    
    def draw(self, surface):
        pygame.draw.rect(surface, settings.COLOR['GRAY'], self.rect)
    
    def update(self):
        self.rect.x = self.x
        self.rect.y = self.y
