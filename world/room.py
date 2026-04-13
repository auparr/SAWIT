import pygame
import settings

LAYOUT_1 = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,1,0,0,0,2,0,1,0,0,0,0,0,0,1],
    [1,0,0,1,0,0,1,0,1,0,0,0,1,0,1,0,1,0,0,1],
    [1,0,0,1,0,0,0,0,1,0,0,0,0,0,1,0,0,0,3,1],
    [1,0,0,0,3,1,0,0,0,0,1,0,1,0,0,0,1,0,0,1],
    [1,1,0,0,1,0,0,1,0,0,0,0,0,0,1,0,0,0,3,1],
    [1,0,0,0,1,0,0,1,0,0,1,3,0,0,1,0,1,0,0,1],
    [1,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,1],
    [1,0,1,0,1,0,1,0,0,1,0,0,3,0,1,0,0,0,0,1],
    [1,4,0,0,1,0,0,0,3,0,0,0,1,0,0,0,1,0,1,1],
    [1,0,0,1,0,0,0,0,0,0,1,0,0,0,1,0,1,0,0,1],
    [1,1,0,0,0,1,0,0,1,0,0,0,0,0,0,0,1,0,3,1],
    [1,0,0,0,1,0,0,1,0,0,0,1,0,1,0,0,0,0,0,1],
    [1,3,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

LAYOUT_2 = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,4,1],
    [1,0,0,1,0,0,1,0,1,0,1,0,0,1,0,0,1,0,0,1],
    [1,0,0,1,0,3,0,0,0,0,1,0,1,0,0,3,0,0,3,1],
    [1,0,1,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,0,1],
    [1,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,0,1],
    [1,0,0,0,1,0,1,0,0,0,0,0,1,0,0,0,1,0,3,1],
    [1,0,0,1,0,0,1,0,1,0,0,0,0,0,1,0,0,0,0,1],
    [1,1,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,1,0,1],
    [1,0,0,1,0,1,0,0,0,0,3,0,1,0,1,0,0,1,0,1],
    [1,0,0,0,0,1,0,1,0,1,0,0,0,0,1,0,1,0,3,1],
    [1,0,1,0,1,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1],
    [1,0,1,0,0,0,1,0,0,0,1,0,0,1,0,1,0,0,3,1],
    [1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

LAYOUT_3 = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,2,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1],
    [1,0,0,1,0,1,0,0,1,0,1,0,1,0,0,1,0,0,0,1],
    [1,0,0,0,0,1,0,3,0,0,0,0,1,0,3,0,0,1,3,1],
    [1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,1,0,1],
    [1,0,1,0,1,0,1,0,1,0,0,0,0,0,1,0,1,0,0,1],
    [1,0,0,0,1,0,1,0,0,0,1,0,0,0,1,0,1,0,3,1],
    [1,0,1,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,0,1],
    [1,0,1,0,1,0,0,0,1,0,0,0,1,0,1,0,1,0,4,1],
    [1,0,0,0,1,0,1,0,0,0,1,0,0,0,1,0,0,0,3,1],
    [1,0,0,1,0,0,1,0,1,0,0,0,1,0,0,0,1,0,0,1],
    [1,1,0,0,0,1,0,0,1,0,1,0,0,0,0,1,0,0,3,1],
    [1,0,0,1,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,1],
    [1,3,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,3,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

LAYOUT = [LAYOUT_1,LAYOUT_2,LAYOUT_3]
class Room:
    def __init__(self, layout):
        self.floor_img = pygame.image.load("assets/floor.png")
        self.floor_img = pygame.transform.scale(self.floor_img, (settings.TILE_SIZE, settings.TILE_SIZE))
        self.wall_img = pygame.image.load("assets/wall.png")
        self.wall_img = pygame.transform.scale(self.wall_img, (settings.TILE_SIZE, settings.TILE_SIZE))
        self.exit_img = pygame.image.load("assets/door.png")
        self.exit_img = pygame.transform.scale(self.exit_img, (settings.TILE_SIZE, settings.TILE_SIZE))
        self.layout = layout
        self.tiles = []
        self.enemies = []
        self.player = None
        self.exit = None

        self.parse_layout();

    def draw(self, surface):
        for row_idx, row in enumerate(self.layout):
            for col_idx, col in enumerate(row):
                x = col_idx * settings.TILE_SIZE
                y = row_idx * settings.TILE_SIZE
                if col == 1:
                    surface.blit(self.wall_img, (x, y))
                else:
                    surface.blit(self.floor_img, (x, y))
        
        if self.exit:
            surface.blit(self.exit_img, (self.exit[0], self.exit[1]))

    def is_wall(self, rect):
        for tile in self.tiles:
            if rect.colliderect(tile):
                return True
        return False

    def parse_layout(self):
        for row_idx, row in enumerate(self.layout):
            for col_idx, col in enumerate(row):

                x = col_idx * settings.TILE_SIZE
                y = row_idx * settings.TILE_SIZE

                if col == 1:
                    self.tiles.append(pygame.Rect(x,y,settings.TILE_SIZE, settings.TILE_SIZE))
                elif col == 2:
                    self.player = (x, y)
                elif col == 3:
                    self.enemies.append((x,y))
                elif col == 4:
                    self.exit = (x,y)


        