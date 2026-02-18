"""
Utility Functions
Helper functions for text rendering and other common tasks.
"""

import pygame
from settings import FONT_NAME, FONT_SIZE, SMALL_FONT_SIZE, TEXT_COLOR


def draw_text(screen, text, size, x, y, color=TEXT_COLOR, center=True):
    """
    Draw text on the screen.
    
    Args:
        screen: Pygame surface to draw on
        text: String to display
        size: Font size
        x: X coordinate
        y: Y coordinate
        color: RGB color tuple (default: TEXT_COLOR)
        center: If True, center the text at (x, y), otherwise use top-left
    """
    font = pygame.font.SysFont(FONT_NAME, size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    
    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)
    
    screen.blit(text_surface, text_rect)


def draw_score(screen, score, x, y, color=TEXT_COLOR):
    """
    Draw the score on the screen.
    
    Args:
        screen: Pygame surface to draw on
        score: Score value to display
        x: X coordinate
        y: Y coordinate
        color: RGB color tuple (default: TEXT_COLOR)
    """
    draw_text(screen, f"Score: {score}", SMALL_FONT_SIZE, x, y, color, center=False)


def draw_game_over(screen, score, window_width, window_height):
    """
    Draw the game over screen.
    
    Args:
        screen: Pygame surface to draw on
        score: Final score
        window_width: Width of the game window
        window_height: Height of the game window
    """
    # Draw semi-transparent overlay
    overlay = pygame.Surface((window_width, window_height))
    overlay.set_alpha(128)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))
    
    # Draw game over text
    draw_text(screen, "GAME OVER", FONT_SIZE, window_width // 2, window_height // 2 - 50)
    draw_text(screen, f"Final Score: {score}", SMALL_FONT_SIZE, window_width // 2, window_height // 2)
    draw_text(screen, "Press SPACE to restart", SMALL_FONT_SIZE, window_width // 2, window_height // 2 + 50)
    draw_text(screen, "Press ESC to quit", SMALL_FONT_SIZE, window_width // 2, window_height // 2 + 90)
