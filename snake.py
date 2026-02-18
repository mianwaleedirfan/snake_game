"""
Snake Class
Handles the snake's position, movement, growth, and rendering.
"""

import pygame
from settings import (
    GRID_SIZE, GRID_WIDTH, GRID_HEIGHT,
    SNAKE_HEAD_COLOR, SNAKE_BODY_COLOR,
    INITIAL_SNAKE_LENGTH
)


class Snake:
    """
    Represents the snake in the game.
    """
    
    def __init__(self):
        """
        Initialize the snake at the center of the screen.
        """
        # Starting position (center of the grid)
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2
        
        # Snake body is a list of [x, y] positions
        # Each position represents a segment of the snake
        self.body = [[start_x, start_y]]
        
        # Add initial body segments to the left of the head
        for i in range(1, INITIAL_SNAKE_LENGTH):
            self.body.append([start_x - i, start_y])
        
        # Direction: [dx, dy] where dx and dy are -1, 0, or 1
        self.direction = [1, 0]  # Start moving right
        
        # Next direction (used to prevent immediate direction reversal)
        self.next_direction = [1, 0]
        
        # Flag to indicate if snake should grow
        self.grow = False
    
    def change_direction(self, new_direction):
        """
        Change the snake's direction.
        Prevents the snake from reversing into itself.
        
        Args:
            new_direction: List [dx, dy] representing the new direction
        """
        # Prevent reversing direction (e.g., can't go left if currently going right)
        if new_direction[0] != -self.direction[0] or new_direction[1] != -self.direction[1]:
            self.next_direction = new_direction
    
    def move(self):
        """
        Move the snake in the current direction.
        """
        # Update direction
        self.direction = self.next_direction
        
        # Calculate new head position
        new_head = [
            self.body[0][0] + self.direction[0],
            self.body[0][1] + self.direction[1]
        ]
        
        # Add new head to the front of the body
        self.body.insert(0, new_head)
        
        # Remove the tail unless the snake is growing
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
    
    def grow_snake(self):
        """
        Mark the snake to grow on the next move.
        """
        self.grow = True
    
    def check_wall_collision(self):
        """
        Check if the snake has collided with the wall.
        
        Returns:
            bool: True if collision detected, False otherwise
        """
        head = self.body[0]
        
        # Check if head is outside the grid boundaries
        if (head[0] < 0 or head[0] >= GRID_WIDTH or
            head[1] < 0 or head[1] >= GRID_HEIGHT):
            return True
        
        return False
    
    def check_self_collision(self):
        """
        Check if the snake has collided with itself.
        
        Returns:
            bool: True if collision detected, False otherwise
        """
        head = self.body[0]
        
        # Check if head position matches any body segment (excluding the head itself)
        if head in self.body[1:]:
            return True
        
        return False
    
    def get_head_position(self):
        """
        Get the current position of the snake's head.
        
        Returns:
            list: [x, y] position of the head
        """
        return self.body[0]
    
    def draw(self, screen):
        """
        Draw the snake on the screen.
        
        Args:
            screen: Pygame surface to draw on
        """
        for i, segment in enumerate(self.body):
            # Calculate pixel position from grid position
            x = segment[0] * GRID_SIZE
            y = segment[1] * GRID_SIZE
            
            # Use different color for head
            color = SNAKE_HEAD_COLOR if i == 0 else SNAKE_BODY_COLOR
            
            # Draw the segment
            pygame.draw.rect(screen, color, (x, y, GRID_SIZE, GRID_SIZE))
            
            # Draw a border for better visibility
            pygame.draw.rect(screen, (0, 0, 0), (x, y, GRID_SIZE, GRID_SIZE), 1)
