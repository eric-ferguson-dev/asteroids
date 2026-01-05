import pygame
import constants as con
from logger import log_state

def main():
    pygame.init()
    screen = pygame.display.set_mode((con.SCREEN_WIDTH, con.SCREEN_HEIGHT))
    pygame_version = pygame.version.ver
    print(f"Starting Asteroids with pygame version: {pygame_version}")
    print(f"Screen width: {con.SCREEN_WIDTH}")
    print(f"Screen height: {con.SCREEN_HEIGHT}")
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        pygame.display.flip()

if __name__ == "__main__":
    main()
