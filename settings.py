"""
Game Settings Configuration
This file contains all the configurable settings for the Snake game.
Modify these values to customize the game behavior and appearance.
"""

# Window dimensions
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# Grid settings
GRID_SIZE = 20  # Size of each grid cell in pixels
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE  # Number of cells horizontally
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE  # Number of cells vertically

# Game speed (frames per second)
# Lower values = slower game, Higher values = faster game
FPS = 10

# Colors (RGB format)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)

# Snake colors
SNAKE_HEAD_COLOR = DARK_GREEN
SNAKE_BODY_COLOR = GREEN

# Food color
FOOD_COLOR = RED

# Background color
BACKGROUND_COLOR = BLACK

# Text colors
TEXT_COLOR = WHITE
SCORE_COLOR = YELLOW

# Font settings
FONT_NAME = 'arial'
FONT_SIZE = 36
SMALL_FONT_SIZE = 24

# Initial snake length
INITIAL_SNAKE_LENGTH = 3

# Game title
GAME_TITLE = "Snake Game - Pygame"
