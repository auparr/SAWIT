import pygame
import settings

BAR_WIDTH = 200   
BAR_HEIGHT = 20      
BAR_X = 20           
BAR_Y = 20          

class HUD:
    def __init__(self, player):
        self.player = player
    
    def draw(self, surface):
        self.draw_hp_bar(surface)
    
    def draw_hp_bar(self, surface):
        pygame.draw.rect(surface, settings.COLOR['RED'], 
                         pygame.Rect(BAR_X, BAR_Y, BAR_WIDTH, BAR_HEIGHT))
        
        current_width = (self.player.hp / self.player.max_hp) * BAR_WIDTH 
        
        pygame.draw.rect(surface, settings.COLOR['GREEN'],
                         pygame.Rect(BAR_X, BAR_Y, current_width, BAR_HEIGHT))
        
        font = pygame.font.SysFont(None, 24)
        text = font.render(f"HP: {self.player.hp}/{self.player.max_hp}", True, settings.COLOR['WHITE'])
        surface.blit(text, (BAR_X, BAR_Y + BAR_HEIGHT + 5))