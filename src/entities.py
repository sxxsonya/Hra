import pygame
import math
from src.settings import *

class GameObject:
    def __init__(self, x, y, width, height, color, image_path=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        try:
            self.image = pygame.image.load(image_path)
            self.image = pygame.transform.scale(self.image, (width, height))
        except:
            self.image = None

    def draw(self, surface):
        if self.image:
            surface.blit(self.image, self.rect)
        else:
            pygame.draw.rect(surface, self.color, self.rect)

class Bullet(GameObject):
    def __init__(self, x, y, target_x, target_y):
        super().__init__(x, y, 10, 10, YELLOW)
        angle = math.atan2(target_y - y, target_x - x)
        self.dx = math.cos(angle) * 10
        self.dy = math.sin(angle) * 10

    def update(self):
        self.rect.x += self.dx
        self.rect.y += self.dy

class ExperienceOrb(GameObject):
    def __init__(self, x, y, value):
        super().__init__(x, y, 15, 15, GREEN)
        self.value = value

class Player(GameObject):
    def __init__(self, x, y, skin_type):
        color = BLUE if skin_type == 1 else (0, 255, 150)
        img = f"assets/player{skin_type}.png"
        super().__init__(x, y, 40, 40, color, img)
        self.speed = 5
        self.hp = 100
        self.xp = 0
        self.level = 1

    def update(self, keys):
        if keys[pygame.K_w] and self.rect.top > 0: self.rect.y -= self.speed
        if keys[pygame.K_s] and self.rect.bottom < HEIGHT: self.rect.y += self.speed
        if keys[pygame.K_a] and self.rect.left > 0: self.rect.x -= self.speed
        if keys[pygame.K_d] and self.rect.right < WIDTH: self.rect.x += self.speed

# --- Nepřátelé s různými vlastnostmi ---
class Enemy(GameObject):
    def __init__(self, x, y, size, color, speed, hp, xp_val, img=None):
        super().__init__(x, y, size, size, color, img)
        self.speed = speed
        self.hp = hp
        self.xp_reward = xp_val

    def update(self, player):
        dx, dy = player.rect.centerx - self.rect.centerx, player.rect.centery - self.rect.centery
        dist = math.hypot(dx, dy)
        if dist != 0:
            self.rect.x += (dx / dist) * self.speed
            self.rect.y += (dy / dist) * self.speed

class Zombie(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y, 35, PURPLE, 2, 2, 20, "assets/enemy_zombie.png")

class Ghost(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y, 30, WHITE, 3, 1, 30, "assets/enemy_ghost.png")

class Boss(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y, 80, RED, 1.5, 20, 500, "assets/enemy_boss.png")