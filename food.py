"""
Food Class
Handles food spawning and rendering.
"""

import pygame
import random
from settings import GRID_SIZE, GRID_WIDTH, GRID_HEIGHT, FOOD_COLOR


class Food:
    """
    Represents the food that the snake eats.
    """
    
    def __init__(self):
        """
        Initialize the food at a random position.
        """
        self.position = [0, 0]
        self.spawn()
    
    def spawn(self, snake_body=None):
        """
        Spawn food at a random position on the grid.
        Ensures food doesn't spawn on the snake's body.
        
        Args:
            snake_body: List of snake body segments to avoid (optional)
        """
        while True:
            # Generate random grid position
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            
            # Check if position is valid (not on snake)
            if snake_body is None or [x, y] not in snake_body:
                self.position = [x, y]
                break
    
    def get_position(self):
        """
        Get the current position of the food.
        
        Returns:
            list: [x, y] position of the food
        """
        return self.position
    
    def draw(self, screen):
        """
        Draw the food on the screen.
        
        Args:
            screen: Pygame surface to draw on
        """
        # Calculate pixel position from grid position
        x = self.position[0] * GRID_SIZE
        y = self.position[1] * GRID_SIZE
        
        # Draw the food as a circle
        center_x = x + GRID_SIZE // 2
        center_y = y + GRID_SIZE // 2
        radius = GRID_SIZE // 2 - 2
        
        pygame.draw.circle(screen, FOOD_COLOR, (center_x, center_y), radius)
