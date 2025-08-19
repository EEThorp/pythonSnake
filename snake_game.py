import pygame
import random
import sys
import os
from enum import Enum

# Initialize Pygame
pygame.init()

# Constants
BORDER_SIZE = 30
PLAYABLE_WIDTH = 700
PLAYABLE_HEIGHT = 700
SCREEN_WIDTH = PLAYABLE_WIDTH + (BORDER_SIZE * 2)
SCREEN_HEIGHT = PLAYABLE_HEIGHT + (BORDER_SIZE * 2)
GRID_SIZE = 20  # Size of each grid cell
GRID_WIDTH = PLAYABLE_WIDTH // GRID_SIZE
GRID_HEIGHT = PLAYABLE_HEIGHT // GRID_SIZE
FPS = 10

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
TRANSPARENT_BLACK = (0, 0, 0, 128)
TEXT_COLOR = (255, 212, 59)  # Custom yellow text color
BUTTON_COLOR = (40, 105, 152)  # Custom blue button color
BORDER_COLOR = (60, 60, 60)  # Dark gray border

class Direction(Enum):
    UP = 0
    DOWN = 1
    LEFT = 2
    RIGHT = 3

class GameState(Enum):
    START_SCREEN = 0
    PLAYING = 1
    GAME_OVER = 2

class SnakeGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Python Snake - Debug your code!")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 72)
        
        # Game state
        self.state = GameState.START_SCREEN
        self.score = 0
        self.background_offset = 0
        
        # Load assets
        self.load_assets()
        
        # Initialize game objects
        self.reset_game()
    
    def load_assets(self):
        """Load all game assets"""
        assets_path = "assets"
        
        # Load background
        self.background = pygame.image.load(os.path.join(assets_path, "background.png"))
        
        # Load snake head sprites
        self.head_sprites = {
            Direction.UP: pygame.image.load(os.path.join(assets_path, "headU.png")),
            Direction.DOWN: pygame.image.load(os.path.join(assets_path, "headD.png")),
            Direction.LEFT: pygame.image.load(os.path.join(assets_path, "headL.png")),
            Direction.RIGHT: pygame.image.load(os.path.join(assets_path, "headR.png"))
        }
        
        # Load snake body sprites
        self.body_sprites = {
            Direction.UP: pygame.image.load(os.path.join(assets_path, "bodyU.png")),
            Direction.DOWN: pygame.image.load(os.path.join(assets_path, "bodyD.png")),
            Direction.LEFT: pygame.image.load(os.path.join(assets_path, "bodyL.png")),
            Direction.RIGHT: pygame.image.load(os.path.join(assets_path, "bodyR.png"))
        }
        
        # Load corner body sprites
        self.corner_sprites = {
            "D2L": pygame.image.load(os.path.join(assets_path, "bodyD2L.png")),
            "D2R": pygame.image.load(os.path.join(assets_path, "bodyD2R.png")),
            "L2U": pygame.image.load(os.path.join(assets_path, "bodyL2U.png")),
            "L2D": pygame.image.load(os.path.join(assets_path, "bodyL2D.png")),
            "R2D": pygame.image.load(os.path.join(assets_path, "bodyR2D.png")),
            "R2U": pygame.image.load(os.path.join(assets_path, "bodyR2U.png")),
            "U2R": pygame.image.load(os.path.join(assets_path, "bodyU2R.png")),
            "U2L": pygame.image.load(os.path.join(assets_path, "bodyU2L.png"))
        }
        
        # Load snake tail sprites
        self.tail_sprites = {
            Direction.UP: pygame.image.load(os.path.join(assets_path, "tailU.png")),
            Direction.DOWN: pygame.image.load(os.path.join(assets_path, "tailD.png")),
            Direction.LEFT: pygame.image.load(os.path.join(assets_path, "tailL.png")),
            Direction.RIGHT: pygame.image.load(os.path.join(assets_path, "tailR.png"))
        }
        
        # Load bug sprite
        self.bug_sprite = pygame.image.load(os.path.join(assets_path, "bug.png"))
        
        # Load logo
        self.logo = pygame.image.load(os.path.join(assets_path, "logo.png"))
    
    def reset_game(self):
        """Reset the game to initial state"""
        # Initialize snake in the middle of the screen
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2
        
        self.snake = Snake(start_x, start_y)
        self.bug = Bug(self.get_random_position())
        self.score = 0
        self.background_offset = 0
    
    def get_random_position(self):
        """Get a random position not occupied by the snake"""
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in [(segment.x, segment.y) for segment in self.snake.segments]:
                return (x, y)
    
    def handle_events(self):
        """Handle all pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if self.state == GameState.START_SCREEN:
                    if event.key == pygame.K_SPACE:
                        self.state = GameState.PLAYING
                        self.reset_game()
                
                elif self.state == GameState.PLAYING:
                    if event.key == pygame.K_UP:
                        self.snake.change_direction(Direction.UP)
                    elif event.key == pygame.K_DOWN:
                        self.snake.change_direction(Direction.DOWN)
                    elif event.key == pygame.K_LEFT:
                        self.snake.change_direction(Direction.LEFT)
                    elif event.key == pygame.K_RIGHT:
                        self.snake.change_direction(Direction.RIGHT)
                
                elif self.state == GameState.GAME_OVER:
                    if event.key == pygame.K_SPACE:
                        self.state = GameState.PLAYING
                        self.reset_game()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.state == GameState.START_SCREEN:
                    # Check if start button is clicked
                    button_rect = pygame.Rect(SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 + 50, 200, 50)
                    if button_rect.collidepoint(event.pos):
                        self.state = GameState.PLAYING
                        self.reset_game()
                
                elif self.state == GameState.GAME_OVER:
                    # Check if restart button is clicked
                    button_rect = pygame.Rect(SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 + 100, 200, 50)
                    if button_rect.collidepoint(event.pos):
                        self.state = GameState.PLAYING
                        self.reset_game()
        
        return True
    
    def update(self):
        """Update game logic"""
        if self.state == GameState.PLAYING:
            # Move snake
            if not self.snake.move():
                # Snake hit wall or itself
                self.state = GameState.GAME_OVER
                return
            
            # Check bug collision
            head = self.snake.segments[0]
            if head.x == self.bug.x and head.y == self.bug.y:
                self.score += 1
                self.snake.grow()
                self.bug = Bug(self.get_random_position())
            
            # Update background scroll
            self.background_offset = (self.background_offset + 1) % self.background.get_height()
    
    def draw_background(self):
        """Draw the scrolling background with border"""
        # Fill entire screen with border color first
        self.screen.fill(BORDER_COLOR)
        
        bg_height = self.background.get_height()
        
        # Draw background twice to create seamless scrolling in playable area
        y1 = self.background_offset - bg_height
        y2 = self.background_offset
        
        # Scale background to fit playable area width
        scaled_bg = pygame.transform.scale(self.background, (PLAYABLE_WIDTH, bg_height))
        
        # Create a surface for the playable area to ensure background stays within bounds
        playable_surface = pygame.Surface((PLAYABLE_WIDTH, PLAYABLE_HEIGHT))
        
        # Draw background on the playable surface with proper clipping
        if y1 + bg_height > 0:  # Only draw if visible
            playable_surface.blit(scaled_bg, (0, y1))
        if y2 < PLAYABLE_HEIGHT:  # Only draw if visible
            playable_surface.blit(scaled_bg, (0, y2))
        
        # Blit the playable surface to the main screen at the correct position
        self.screen.blit(playable_surface, (BORDER_SIZE, BORDER_SIZE))
        
        # Draw border lines to clearly define the playable area
        pygame.draw.rect(self.screen, WHITE, (BORDER_SIZE - 2, BORDER_SIZE - 2, PLAYABLE_WIDTH + 4, PLAYABLE_HEIGHT + 4), 2)
    
    def draw_start_screen(self):
        """Draw the start screen"""
        self.draw_background()
        
        # Create semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Draw logo
        logo_rect = self.logo.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 150))
        self.screen.blit(self.logo, logo_rect)
        
        # Draw title
        title_text = self.big_font.render("Debug your python code!", True, TEXT_COLOR)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50))
        self.screen.blit(title_text, title_rect)
        
        # Draw start button
        button_rect = pygame.Rect(SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 + 50, 200, 50)
        pygame.draw.rect(self.screen, BUTTON_COLOR, button_rect)
        pygame.draw.rect(self.screen, WHITE, button_rect, 2)
        
        button_text = self.font.render("START", True, WHITE)
        button_text_rect = button_text.get_rect(center=button_rect.center)
        self.screen.blit(button_text, button_text_rect)
        
        # Draw instructions
        inst_text = self.font.render("Use arrow keys to move, Space to start", True, TEXT_COLOR)
        inst_rect = inst_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 150))
        self.screen.blit(inst_text, inst_rect)
    
    def draw_game(self):
        """Draw the main game"""
        self.draw_background()
        
        # Draw snake
        self.snake.draw(self.screen, self.head_sprites, self.body_sprites, 
                       self.corner_sprites, self.tail_sprites)
        
        # Draw bug
        self.bug.draw(self.screen, self.bug_sprite)
        
        # Draw score in the border area
        score_text = self.font.render(f"Bugs Debugged: {self.score}", True, TEXT_COLOR)
        self.screen.blit(score_text, (10, 5))
    
    def draw_game_over(self):
        """Draw the game over screen"""
        self.draw_game()  # Draw the frozen game state
        
        # Create semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Draw game over text
        game_over_text = self.big_font.render("GAME OVER", True, TEXT_COLOR)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 100))
        self.screen.blit(game_over_text, game_over_rect)
        
        # Draw final score
        score_text = self.font.render(f"{self.score} bugs debugged from your code!", True, TEXT_COLOR)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50))
        self.screen.blit(score_text, score_rect)
        
        # Draw restart button
        button_rect = pygame.Rect(SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 + 100, 200, 50)
        pygame.draw.rect(self.screen, BUTTON_COLOR, button_rect)
        pygame.draw.rect(self.screen, WHITE, button_rect, 2)
        
        button_text = self.font.render("RESTART", True, WHITE)
        button_text_rect = button_text.get_rect(center=button_rect.center)
        self.screen.blit(button_text, button_text_rect)
        
        # Draw instructions
        inst_text = self.font.render("Press Space or click to restart", True, TEXT_COLOR)
        inst_rect = inst_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 200))
        self.screen.blit(inst_text, inst_rect)
    
    def draw(self):
        """Draw everything based on current state"""
        if self.state == GameState.START_SCREEN:
            self.draw_start_screen()
        elif self.state == GameState.PLAYING:
            self.draw_game()
        elif self.state == GameState.GAME_OVER:
            self.draw_game_over()
        
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()


class SnakeSegment:
    def __init__(self, x, y, direction):
        self.x = x
        self.y = y
        self.direction = direction
        self.prev_direction = direction


class Snake:
    def __init__(self, x, y):
        self.segments = [
            SnakeSegment(x, y, Direction.RIGHT),
            SnakeSegment(x - 1, y, Direction.RIGHT)
        ]
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
        self.grow_pending = False
    
    def change_direction(self, new_direction):
        """Change snake direction, preventing 180-degree turns"""
        opposite_directions = {
            Direction.UP: Direction.DOWN,
            Direction.DOWN: Direction.UP,
            Direction.LEFT: Direction.RIGHT,
            Direction.RIGHT: Direction.LEFT
        }
        
        if new_direction != opposite_directions.get(self.direction):
            self.next_direction = new_direction
    
    def move(self):
        """Move the snake forward"""
        self.direction = self.next_direction
        
        # Get head position
        head = self.segments[0]
        new_x, new_y = head.x, head.y
        
        # Calculate new head position
        if self.direction == Direction.UP:
            new_y -= 1
        elif self.direction == Direction.DOWN:
            new_y += 1
        elif self.direction == Direction.LEFT:
            new_x -= 1
        elif self.direction == Direction.RIGHT:
            new_x += 1
        
        # Check wall collision
        if new_x < 0 or new_x >= GRID_WIDTH or new_y < 0 or new_y >= GRID_HEIGHT:
            return False
        
        # Check self collision
        for segment in self.segments:
            if segment.x == new_x and segment.y == new_y:
                return False
        
        # Move segments
        for i in range(len(self.segments) - 1, 0, -1):
            self.segments[i].prev_direction = self.segments[i].direction
            self.segments[i].x = self.segments[i - 1].x
            self.segments[i].y = self.segments[i - 1].y
            self.segments[i].direction = self.segments[i - 1].direction
        
        # Move head
        head.prev_direction = head.direction
        head.x = new_x
        head.y = new_y
        head.direction = self.direction
        
        # Add new segment if growing
        if self.grow_pending:
            tail = self.segments[-1]
            # Calculate tail position based on its direction
            tail_x, tail_y = tail.x, tail.y
            if tail.direction == Direction.UP:
                tail_y += 1
            elif tail.direction == Direction.DOWN:
                tail_y -= 1
            elif tail.direction == Direction.LEFT:
                tail_x += 1
            elif tail.direction == Direction.RIGHT:
                tail_x -= 1
            
            self.segments.append(SnakeSegment(tail_x, tail_y, tail.direction))
            self.grow_pending = False
        
        return True
    
    def grow(self):
        """Mark snake to grow on next move"""
        self.grow_pending = True
    
    def get_corner_sprite_key(self, prev_dir, curr_dir):
        """Get the correct corner sprite key based on direction change"""
        direction_map = {
            Direction.UP: "U",
            Direction.DOWN: "D", 
            Direction.LEFT: "L",
            Direction.RIGHT: "R"
        }
        
        prev_char = direction_map[prev_dir]
        curr_char = direction_map[curr_dir]
        return f"{prev_char}2{curr_char}"
    
    def draw(self, screen, head_sprites, body_sprites, corner_sprites, tail_sprites):
        """Draw the snake"""
        for i, segment in enumerate(self.segments):
            # Offset by border size to draw in playable area
            x = (segment.x * GRID_SIZE) + BORDER_SIZE
            y = (segment.y * GRID_SIZE) + BORDER_SIZE
            
            if i == 0:  # Head
                sprite = head_sprites[segment.direction]
            elif i == len(self.segments) - 1:  # Tail
                sprite = tail_sprites[segment.direction]
            else:  # Body
                # Check if this is a corner piece
                next_segment = self.segments[i - 1]
                if segment.direction != next_segment.direction:
                    # This is a corner - use corner sprite
                    corner_key = self.get_corner_sprite_key(segment.direction, next_segment.direction)
                    if corner_key in corner_sprites:
                        sprite = corner_sprites[corner_key]
                    else:
                        sprite = body_sprites[segment.direction]
                else:
                    sprite = body_sprites[segment.direction]
            
            screen.blit(sprite, (x, y))


class Bug:
    def __init__(self, position):
        self.x, self.y = position
    
    def draw(self, screen, bug_sprite):
        """Draw the bug"""
        # Offset by border size to draw in playable area
        x = (self.x * GRID_SIZE) + BORDER_SIZE
        y = (self.y * GRID_SIZE) + BORDER_SIZE
        screen.blit(bug_sprite, (x, y))


if __name__ == "__main__":
    game = SnakeGame()
    game.run()
