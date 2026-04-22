# main.py
import pygame
import sys
from src.settings import *
from src.states import GameState

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Moje OOP Hra")
    clock = pygame.time.Clock()
    
    game_state = GameState()

    running = True
    while running:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        
        # Logika
        game_state.update(keys, events)
        
        # Vykreslování
        game_state.draw(screen)
        pygame.display.flip()
        
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()