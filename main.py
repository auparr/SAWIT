import pygame
import sys
import settings
import random
from world.room import Room, LAYOUT
from entities.player import Player
from entities.enemy import Pocong, Kuntilanak, Genderuwo, Leak
from ui.hud import HUD

pygame.init()
screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT))
pygame.display.set_caption("SAWIT: Sang Arkeolog Wani Ing Terjang")
clock = pygame.time.Clock()

def start_game():
    room = Room(random.choice(LAYOUT))
    player = Player(room.player[0], room.player[1])
    hud = HUD(player)
    
    enemies = []
    for pos in room.enemies:
        e = random.choice([Pocong, Kuntilanak, Genderuwo, Leak])
        enemies.append(e(pos[0], pos[1]))
    
    return room, player, hud, enemies

room, player, hud, enemies = start_game()

game_state = "menu"

story_lines = [
    "Tahun 2024. Hutan Jawa Tengah.",
    "",
    "Raka, seorang arkeolog muda asal Solo, menemukan",
    "sebuah candi tersembunyi yang belum",
    "pernah terpetakan sebelumnya.",
    "",
    "Di dalamnya tersimpan Harta Karun Nusantara,",
    "artefak legendaris yang telah hilang berabad-abad.",
    "",
    "Namun candi ini tidak kosong...",
    "",
    "Press ENTER to continue"
]

ending_lines = [
    "Raka berhasil menemukan Harta Karun Nusantara.",
    "",
    "Di balik kegelapan dan kutukan candi,",
    "keberanian seorang arkeolog muda Solo",
    "ini akhirnya membuahkan hasil...",
    "",
    "\"Tunas Sawit Emas\"",
    "begitulah nama artefak itu dituliskan. dan kini,",
    "ia akan kembali ke tangan yang semestinya",
    "",
    "SAWIT: Sang Arkeolog Wani Ing Terjang.",
    "",
    "Press ENTER to continue"
]

print(room.enemies)
running = True
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_j and game_state == "playing":
                for enemy in enemies[:]:
                    hit = player.attack_enemy(enemy)
                    if hit and not enemy.is_alive():
                        enemies.remove(enemy)
                        
            if game_state == "menu" and event.key == pygame.K_RETURN:
                game_state = "story"
                
            elif game_state == "story" and event.key == pygame.K_RETURN:
                room, player, hud, enemies = start_game() 
                game_state = "playing"
                
            elif game_state == "game_over" and event.key == pygame.K_r:
                room, player, hud, enemies = start_game()
                game_state = "playing"
                
            elif game_state == "ending" and event.key == pygame.K_RETURN:
                game_state = "menu"

    if game_state == "playing":
        keys = pygame.key.get_pressed()
        player.handle_input(keys, room)
        
        if not player.is_alive():
            game_state = "game_over"
        
        exit_rect = pygame.Rect(room.exit[0], room.exit[1], settings.TILE_SIZE, settings.TILE_SIZE)
        if player.rect.colliderect(exit_rect):
            game_state = "ending" 

        screen.fill(settings.COLOR['BLACK'])
        room.draw(screen)

        for enemy in enemies:
            enemy.update(player)
            enemy.draw(screen)

        player.update()
        player.draw(screen)
        hud.draw(screen)
    
    elif game_state == "game_over":
        screen.fill(settings.COLOR['BLACK'])
        font_big = pygame.font.SysFont(None, 80)
        font_small = pygame.font.SysFont(None, 40)
        
        gameover_text = font_big.render("GAME OVER", True, settings.COLOR['RED'])
        restart_text = font_small.render("Press R to Restart", True, settings.COLOR['WHITE'])
        
        screen.blit(gameover_text, (settings.WIDTH // 2 - gameover_text.get_width() // 2, settings.HEIGHT // 2 - 100))
        screen.blit(restart_text, (settings.WIDTH // 2 - restart_text.get_width() // 2, settings.HEIGHT // 2 + 50))
    
    elif game_state == "menu":
        screen.fill(settings.COLOR['BLACK'])
        font_big = pygame.font.SysFont(None, 100)
        font_small = pygame.font.SysFont(None, 40)
        
        title_text = font_big.render("SAWIT", True, settings.COLOR['YELLOW'])
        subtitle_text = font_small.render("Sang Arkeolog Wani Ing Terjang", True, settings.COLOR['WHITE'])
        start_text = font_small.render("Press ENTER to Start", True, settings.COLOR['WHITE'])
        
        screen.blit(title_text, (settings.WIDTH // 2 - title_text.get_width() // 2, settings.HEIGHT // 2 - 150))
        screen.blit(subtitle_text, (settings.WIDTH // 2 - subtitle_text.get_width() // 2, settings.HEIGHT // 2 - 30))
        screen.blit(start_text, (settings.WIDTH // 2 - start_text.get_width() // 2, settings.HEIGHT // 2 + 100))
        
    elif game_state == "story":
        screen.fill(settings.COLOR['BLACK'])
        font_story = pygame.font.SysFont(None, 36)
        
        total_height = len(story_lines) * 40
        start_y = settings.HEIGHT // 2 - total_height // 2
        
        for i, line in enumerate(story_lines):
            color = settings.COLOR['YELLOW'] if i == len(story_lines)-1 else settings.COLOR['WHITE']
            text_surface = font_story.render(line, True, color)
            screen.blit(text_surface, (settings.WIDTH // 2 - text_surface.get_width() // 2, start_y + (i * 40)))

    elif game_state == "ending":
        screen.fill(settings.COLOR['BLACK'])
        font_ending = pygame.font.SysFont(None, 36)
        
        total_height = len(ending_lines) * 40
        start_y = settings.HEIGHT // 2 - total_height // 2
        
        for i, line in enumerate(ending_lines):
            color = settings.COLOR['YELLOW'] if i == len(ending_lines)-1 else settings.COLOR['WHITE']
            text_surface = font_ending.render(line, True, color)
            screen.blit(text_surface, (settings.WIDTH // 2 - text_surface.get_width() // 2, start_y + (i * 40)))

    pygame.display.update()
    clock.tick(settings.FPS)