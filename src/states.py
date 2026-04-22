import pygame
import sys
import random
from src.settings import *
from src.entities import Player, Zombie, Ghost, Boss, Bullet, ExperienceOrb

class Button:
    def __init__(self, x, y, w, h, text, color, h_color):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.color = color
        self.h_color = h_color
        self.font = pygame.font.SysFont("Verdana", 25, bold=True)

    def draw(self, surf):
        m_pos = pygame.mouse.get_pos()
        col = self.h_color if self.rect.collidepoint(m_pos) else self.color
        pygame.draw.rect(surf, col, self.rect, border_radius=12)
        pygame.draw.rect(surf, WHITE, self.rect, 2, border_radius=12)
        t_surf = self.font.render(self.text, True, WHITE)
        surf.blit(t_surf, (self.rect.centerx - t_surf.get_width()//2, self.rect.centery - t_surf.get_height()//2))

    def is_clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos)

class GameState:
    def __init__(self):
        self.state = "MENU"
        self.level = 1
        self.skin = 1
        self.bullets = []
        self.enemies = []
        self.orbs = []
        
        # UI Tlačítka
        self.btn_start = Button(WIDTH//2-100, 220, 200, 50, "HRÁT", (50, 150, 50), (70, 200, 70))
        self.btn_skin = Button(WIDTH//2-100, 290, 200, 50, "ZMĚNIT SKIN", (50, 50, 150), (70, 70, 200))
        self.btn_exit = Button(WIDTH//2-100, 360, 200, 50, "ODEJÍT", (150, 50, 50), (200, 70, 70))

    def start_game(self):
        self.player = Player(WIDTH//2, HEIGHT//2, self.skin)
        self.enemies = [Zombie(random.randint(0, WIDTH), 0) for _ in range(5)]
        self.bullets = []
        self.orbs = []
        self.state = "PLAYING"

    def update(self, keys, events):
        for event in events:
            if self.state == "MENU":
                if self.btn_start.is_clicked(event): self.start_game()
                if self.btn_skin.is_clicked(event): self.skin = 2 if self.skin == 1 else 1
                if self.btn_exit.is_clicked(event): pygame.quit(); sys.exit()
            
            elif self.state == "PLAYING":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    m_x, m_y = pygame.mouse.get_pos()
                    self.bullets.append(Bullet(self.player.rect.centerx, self.player.rect.centery, m_x, m_y))
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.state = "PAUSED"

        if self.state == "PLAYING":
            self.player.update(keys)
            
            # Kulky a kolize s nepřáteli
            for b in self.bullets[:]:
                b.update()
                for e in self.enemies[:]:
                    if b.rect.colliderect(e.rect):
                        e.hp -= 1
                        if b in self.bullets: self.bullets.remove(b)
                        if e.hp <= 0:
                            self.orbs.append(ExperienceOrb(e.rect.x, e.rect.y, e.xp_reward))
                            self.enemies.remove(e)
                if b.rect.x < 0 or b.rect.x > WIDTH or b.rect.y < 0 or b.rect.y > HEIGHT:
                    if b in self.bullets: self.bullets.remove(b)

            # Sběr XP
            for o in self.orbs[:]:
                if self.player.rect.colliderect(o.rect):
                    self.player.xp += o.value
                    self.orbs.remove(o)
                    if self.player.xp >= 100: # Level UP
                        self.player.level += 1
                        self.player.xp = 0
                        self.level = 2 # Automatický přechod do levelu 2
                        self.enemies.append(Boss(WIDTH//2, -100))

            # Nepřátelé a kolize s hráčem
            for e in self.enemies:
                e.update(self.player)
                if self.player.rect.colliderect(e.rect):
                    self.player.hp -= 0.5
            
            if self.player.hp <= 0: self.state = "GAME_OVER"

    def draw(self, surf):
        surf.fill((20, 20, 25))
        if self.state == "MENU":
            title = pygame.font.SysFont("Arial", 60, bold=True).render("ZOMBIE SURVIVOR", True, WHITE)
            surf.blit(title, (WIDTH//2 - title.get_width()//2, 80))
            self.btn_start.draw(surf)
            self.btn_skin.draw(surf)
            self.btn_exit.draw(surf)
        
        elif self.state == "PLAYING":
            for o in self.orbs: o.draw(surf)
            for b in self.bullets: b.draw(surf)
            for e in self.enemies: e.draw(surf)
            self.player.draw(surf)
            
            # UI - HP a XP bar
            pygame.draw.rect(surf, (50, 0, 0), (20, 20, 200, 15)) # HP pozadí
            pygame.draw.rect(surf, RED, (20, 20, self.player.hp * 2, 15)) # HP bar
            pygame.draw.rect(surf, (0, 50, 0), (20, 40, 200, 10)) # XP pozadí
            pygame.draw.rect(surf, GREEN, (20, 40, self.player.xp * 2, 10)) # XP bar
            
            info = pygame.font.SysFont("Arial", 20).render(f"Level: {self.player.level} | Kůže: {self.skin}", True, WHITE)
            surf.blit(info, (20, 60))