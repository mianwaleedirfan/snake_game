# Snake Game - Pygame

A classic Snake game implementation using Python and Pygame with clean, modular, object-oriented code.

## Features

- **Classic Snake Gameplay**: Control the snake to eat food and grow longer
- **Score Tracking**: Keep track of your score as you eat food
- **Collision Detection**: Game ends when snake hits walls or itself
- **Game Over Screen**: Displays final score with restart option
- **Adjustable Settings**: Easily customize game speed, colors, and grid size
- **Clean OOP Design**: Modular code structure for easy maintenance and extension

## Project Structure

```
snake_game/
├── main.py          # Entry point, initializes Pygame and game loop
├── settings.py      # Game configuration (colors, speed, grid size, etc.)
├── game.py          # Main game logic and state management
├── snake.py         # Snake class (movement, growth, collision)
├── food.py          # Food class (spawning, rendering)
├── utils.py         # Utility functions (text rendering, etc.)
├── assets/          # Assets folder (for future images/sounds)
│   ├── images/
│   └── sounds/
└── README.md        # This file
```

## Requirements

- Python 3.7 or higher
- Pygame library

## Installation

1. **Install Python** (if not already installed):
   - Download from [python.org](https://www.python.org/downloads/)
   - Make sure to add Python to PATH during installation

2. **Install Pygame**:
   ```bash
   pip install pygame
   ```

## How to Run

1. Navigate to the game directory:
   ```bash
   cd snake_game
   ```

2. Run the game:
   ```bash
   python main.py
   ```

## Controls

- **Arrow Keys**: Control snake direction
  - ↑ Up Arrow: Move up
  - ↓ Down Arrow: Move down
  - ← Left Arrow: Move left
  - → Right Arrow: Move right

- **Game Over Screen**:
  - SPACE: Restart game
  - ESC: Quit game

## Gameplay Rules

1. Use arrow keys to control the snake's direction
2. Eat the red food to grow longer and increase your score
3. Avoid hitting the walls
4. Avoid running into your own body
5. The game ends when you collide with a wall or yourself

## Customization

You can customize the game by editing `settings.py`:

- **Game Speed**: Adjust `FPS` (default: 10)
  - Lower values = slower game
  - Higher values = faster game

- **Window Size**: Change `WINDOW_WIDTH` and `WINDOW_HEIGHT`

- **Grid Size**: Modify `GRID_SIZE` for larger/smaller cells

- **Colors**: Customize all colors (snake, food, background, etc.)

- **Initial Snake Length**: Change `INITIAL_SNAKE_LENGTH`

## Code Structure

### main.py
Entry point that initializes Pygame, creates the game window, and runs the main game loop.

### settings.py
Contains all configurable parameters including:
- Window dimensions
- Grid settings
- Colors
- Game speed (FPS)
- Font settings

### game.py
Main `Game` class that:
- Manages game state
- Handles user input
- Coordinates snake and food
- Detects collisions
- Tracks score

### snake.py
`Snake` class that handles:
- Snake movement and direction
- Growth mechanics
- Collision detection (walls and self)
- Rendering

### food.py
`Food` class that handles:
- Random food spawning
- Avoiding snake body when spawning
- Rendering

### utils.py
Utility functions for:
- Text rendering
- Score display
- Game over screen

## Future Enhancements

Potential features to add:
- Sound effects and background music
- High score tracking
- Different difficulty levels
- Power-ups and obstacles
- Multiple game modes
- Pause functionality
- Better graphics and animations

## License

This project is open source and available for educational purposes.

## Author

Created as a modular Snake game implementation using Python and Pygame.
