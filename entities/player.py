from entities.game_object import GameObject
import settings
import pygame

class Player(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, settings.TILE_SIZE, settings.TILE_SIZE)
        self.image = pygame.image.load("assets/raka.png")
        self.image = pygame.transform.scale(self.image, (settings.TILE_SIZE, settings.TILE_SIZE))
        self.hp = settings.player_stats['hp']
        self.attack = settings.player_stats['attack']
        self.speed = settings.player_stats['speed']
        self.max_hp = settings.player_stats['hp']

    
    def handle_input(self, keys, room):
        old_x = self.x
        old_y = self.y
        
        if keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_d]:
            self.x += self.speed
        if keys[pygame.K_w]:
            self.y -= self.speed
        if keys[pygame.K_s]:
            self.y += self.speed
        
        self.rect.x = self.x
        self.rect.y = self.y
        
        if room.is_wall(self.rect):
            self.x = old_x
            self.y = old_y
        
    
    def take_damage(self, amount):
        if self.is_alive():
            self.hp = max(0, self.hp - amount)

    def is_alive(self):
        return self.hp > 0
    
    def attack_enemy(self, enemy):
        dx = enemy.x - self.x
        dy = enemy.y - self.y
        distance = (dx**2 + dy**2) ** 0.5
        
        if distance <= 80:
            enemy.take_damage(self.attack)
            return True
        return False
    
    def draw(self, surface):
        surface.blit(self.image, self.rect)
    
    def update(self):
        super().update()

