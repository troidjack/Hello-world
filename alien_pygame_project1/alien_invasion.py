import sys
import pygame
from setting import setting
def run_game():
    pygame.init()
    screen=pygame.display.set_mode((1200,800))
    pygame.display.set_caption("Alien Invasion")
    bg_color=(230,230,230)
    while True:
        screen.fill(bg_color)
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                sys.exit()
        pygame.display.flip()
 
run_game()
