"""
Game Class
Main game logic, state management, and coordination between components.
"""

import pygame
from snake import Snake
from food import Food
from utils import draw_score, draw_game_over
from settings import (
    BACKGROUND_COLOR, SCORE_COLOR,
    WINDOW_WIDTH, WINDOW_HEIGHT
)


class Game:
    """
    Main game class that manages game state and coordinates all components.
    """
    
    def __init__(self, screen):
        """
        Initialize the game.
        
        Args:
            screen: Pygame surface to draw on
        """
        self.screen = screen
        self.reset_game()
    
    def reset_game(self):
        """
        Reset the game to initial state.
        """
        # Create game objects
        self.snake = Snake()
        self.food = Food()
        
        # Ensure food doesn't spawn on snake
        self.food.spawn(self.snake.body)
        
        # Game state
        self.score = 0
        self.game_over = False
    
    def handle_events(self, event):
        """
        Handle user input events.
        
        Args:
            event: Pygame event object
        """
        if event.type == pygame.KEYDOWN:
            if self.game_over:
                # Handle game over screen inputs
                if event.key == pygame.K_SPACE:
                    self.reset_game()
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()
            else:
                # Handle snake movement
                if event.key == pygame.K_UP:
                    self.snake.change_direction([0, -1])
                elif event.key == pygame.K_DOWN:
                    self.snake.change_direction([0, 1])
                elif event.key == pygame.K_LEFT:
                    self.snake.change_direction([-1, 0])
                elif event.key == pygame.K_RIGHT:
                    self.snake.change_direction([1, 0])
    
    def update(self):
        """
        Update game state.
        """
        # Don't update if game is over
        if self.game_over:
            return
        
        # Move the snake
        self.snake.move()
        
        # Check for collisions
        if self.snake.check_wall_collision() or self.snake.check_self_collision():
            self.game_over = True
            return
        
        # Check if snake ate the food
        if self.snake.get_head_position() == self.food.get_position():
            self.snake.grow_snake()
            self.score += 1
            # Spawn new food, avoiding the snake's body
            self.food.spawn(self.snake.body)
    
    def draw(self):
        """
        Draw all game elements.
        """
        # Clear screen
        self.screen.fill(BACKGROUND_COLOR)
        
        # Draw game objects
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        
        # Draw score
        draw_score(self.screen, self.score, 10, 10, SCORE_COLOR)
        
        # Draw game over screen if needed
        if self.game_over:
            draw_game_over(self.screen, self.score, WINDOW_WIDTH, WINDOW_HEIGHT)
