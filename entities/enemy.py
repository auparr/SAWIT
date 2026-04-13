import pygame
from entities.game_object import GameObject
import settings

class Enemy(GameObject):
    def __init__(self, x, y, hp, damage, speed, color):
        super().__init__(x, y, settings.TILE_SIZE, settings.TILE_SIZE)
        self.hp = hp
        self.damage = damage
        self.speed = speed
        self.max_hp = hp
        self.color = color
        self.attack_cooldown = 10
        self.last_attack_time = 0
        self.hit_time = 0
        self.hit_duration = 150  
        self.image = None

    def take_damage(self, amount):
        if self.is_alive():
            self.hp = max(0, self.hp - amount)
            self.hit_time = pygame.time.get_ticks()

    def is_alive(self):
        return self.hp > 0

    def draw(self, surface):
        now = pygame.time.get_ticks()
        if now - self.hit_time < self.hit_duration:
            pygame.draw.rect(surface, (255, 0, 0), self.rect)
        else:
            if self.image:
                surface.blit(self.image, self.rect)
            else:
                pygame.draw.rect(surface, self.color, self.rect)

    def move_to_player(self, player):
        dx = player.x - self.x
        dy = player.y - self.y
        distance = (dx**2 + dy**2) ** 0.5
        if distance < 200:
            if distance > 0:
                self.x += (dx / distance) * self.speed
                self.y += (dy / distance) * self.speed

    def can_attack(self):
        now = pygame.time.get_ticks()
        if now - self.last_attack_time >= self.attack_cooldown * 100:
            return True
        return False

    def attack_player(self, player):
        dx = player.x - self.x
        dy = player.y - self.y
        distance = (dx**2 + dy**2) ** 0.5
        if distance <= 60 and self.can_attack():
            player.take_damage(self.damage)
            self.last_attack_time = pygame.time.get_ticks()

    def update(self, player):
        self.move_to_player(player)
        self.attack_player(player)
        super().update()

class Pocong(Enemy):
    def __init__(self, x, y):
        stat = settings.enemies_stats['pocong']
        super().__init__(x, y, stat['hp'], stat['damage'], stat['speed'], (settings.COLOR['WHITE']))
        self.image = pygame.image.load("assets/pocong.png")
        self.image = pygame.transform.scale(self.image, (settings.TILE_SIZE, settings.TILE_SIZE))

class Kuntilanak(Enemy):
    def __init__(self, x, y):
        stat = settings.enemies_stats['kuntilanak']
        super().__init__(x, y, stat['hp'], stat['damage'], stat['speed'], (settings.COLOR['PINK']))
        self.image = pygame.image.load("assets/kuntilanak.png")
        self.image = pygame.transform.scale(self.image, (settings.TILE_SIZE, settings.TILE_SIZE))

class Genderuwo(Enemy):
    def __init__(self, x, y):
        stat = settings.enemies_stats['genderuwo']
        super().__init__(x, y, stat['hp'], stat['damage'], stat['speed'], (settings.COLOR['BLACK']))
        self.image = pygame.image.load("assets/genderuwo.png")
        self.image = pygame.transform.scale(self.image, (settings.TILE_SIZE, settings.TILE_SIZE))

class Leak(Enemy):
    def __init__(self, x, y):
        stat = settings.enemies_stats['leak']
        super().__init__(x, y, stat['hp'], stat['damage'], stat['speed'], (settings.COLOR['ORANGE']))
        self.image = pygame.image.load("assets/leak.png")
        self.image = pygame.transform.scale(self.image, (settings.TILE_SIZE, settings.TILE_SIZE))