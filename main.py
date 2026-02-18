"""
Main Entry Point for Snake Game
This file initializes Pygame and starts the game loop.
"""

import pygame
import sys
from game import Game
from settings import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, GAME_TITLE


def main():
    """
    Main function that initializes Pygame and runs the game.
    """
    # Initialize Pygame
    pygame.init()
    
    # Create the game window
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption(GAME_TITLE)
    
    # Create a clock object to control frame rate
    clock = pygame.time.Clock()
    
    # Create the game instance
    game = Game(screen)
    
    # Main game loop
    running = True
    while running:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Pass events to the game for handling
            game.handle_events(event)
        
        # Update game state
        game.update()
        
        # Draw everything
        game.draw()
        
        # Update the display
        pygame.display.flip()
        
        # Control frame rate
        clock.tick(FPS)
    
    # Quit Pygame
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
