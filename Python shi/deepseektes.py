import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 600, 650
GRID_SIZE = 30
GRID_WIDTH, GRID_HEIGHT = WIDTH // GRID_SIZE, HEIGHT // GRID_SIZE
FPS = 60

# Colors
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
PINK = (255, 192, 203)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)

# Create the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pac-Man Clone")
clock = pygame.time.Clock()

# Maze layout (0 = empty, 1 = wall, 2 = dot, 3 = power pellet)
maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 1, 2, 1],
    [1, 3, 1, 0, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 0, 1, 3, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 2, 1, 1, 0, 0, 0, 0, 1, 1, 2, 1, 1, 1, 1, 1],
    [0, 0, 0, 0, 1, 2, 1, 1, 0, 0, 0, 0, 1, 1, 2, 1, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 2, 1, 1, 0, 0, 0, 0, 1, 1, 2, 1, 1, 1, 1, 1],
    [0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 2, 1, 1, 0, 0, 0, 0, 1, 1, 2, 1, 1, 1, 1, 1],
    [0, 0, 0, 0, 1, 2, 1, 1, 0, 0, 0, 0, 1, 1, 2, 1, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 2, 1, 1, 0, 0, 0, 0, 1, 1, 2, 1, 1, 1, 1, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 2, 1],
    [1, 3, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 3, 1],
    [1, 1, 1, 2, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 2, 1, 1, 1],
    [1, 2, 2, 2, 2, 2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 1, 1, 1, 1, 1, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)
STOP = (0, 0)

class PacMan:
    def __init__(self):
        self.x = 10
        self.y = 16
        self.direction = STOP
        self.next_direction = STOP
        self.score = 0
        self.lives = 3
        self.power_up = 0
        self.mouth_open = True
        self.mouth_change_timer = 0

    def update(self):
        # Try to change direction if requested
        if self.can_move(self.next_direction):
            self.direction = self.next_direction
        
        # Move if possible
        if self.can_move(self.direction):
            self.x += self.direction[0]
            self.y += self.direction[1]
            
            # Check for dots
            if maze[self.y][self.x] == 2:
                maze[self.y][self.x] = 0
                self.score += 10
            # Check for power pellets
            elif maze[self.y][self.x] == 3:
                maze[self.y][self.x] = 0
                self.score += 50
                self.power_up = 300  # Power-up lasts for 300 frames (5 seconds at 60 FPS)
                
        # Handle mouth animation
        self.mouth_change_timer += 1
        if self.mouth_change_timer >= 5:
            self.mouth_open = not self.mouth_open
            self.mouth_change_timer = 0
            
        # Decrease power-up timer
        if self.power_up > 0:
            self.power_up -= 1

    def can_move(self, direction):
        new_x = self.x + direction[0]
        new_y = self.y + direction[1]
        
        # Check boundaries
        if new_x < 0 or new_x >= GRID_WIDTH or new_y < 0 or new_y >= GRID_HEIGHT:
            return False
            
        # Check if the new position is a wall
        if maze[new_y][new_x] == 1:
            return False
            
        return True

    def draw(self):
        # Draw Pac-Man
        center_x = self.x * GRID_SIZE + GRID_SIZE // 2
        center_y = self.y * GRID_SIZE + GRID_SIZE // 2
        
        if self.mouth_open:
            # Draw Pac-Man with mouth open
            if self.direction == RIGHT:
                pygame.draw.circle(screen, YELLOW, (center_x, center_y), GRID_SIZE // 2)
                pygame.draw.polygon(screen, BLACK, [
                    (center_x, center_y),
                    (center_x + GRID_SIZE // 2, center_y - GRID_SIZE // 4),
                    (center_x + GRID_SIZE // 2, center_y + GRID_SIZE // 4)
                ])
            elif self.direction == LEFT:
                pygame.draw.circle(screen, YELLOW, (center_x, center_y), GRID_SIZE // 2)
                pygame.draw.polygon(screen, BLACK, [
                    (center_x, center_y),
                    (center_x - GRID_SIZE // 2, center_y - GRID_SIZE // 4),
                    (center_x - GRID_SIZE // 2, center_y + GRID_SIZE // 4)
                ])
            elif self.direction == UP:
                pygame.draw.circle(screen, YELLOW, (center_x, center_y), GRID_SIZE // 2)
                pygame.draw.polygon(screen, BLACK, [
                    (center_x, center_y),
                    (center_x - GRID_SIZE // 4, center_y - GRID_SIZE // 2),
                    (center_x + GRID_SIZE // 4, center_y - GRID_SIZE // 2)
                ])
            elif self.direction == DOWN:
                pygame.draw.circle(screen, YELLOW, (center_x, center_y), GRID_SIZE // 2)
                pygame.draw.polygon(screen, BLACK, [
                    (center_x, center_y),
                    (center_x - GRID_SIZE // 4, center_y + GRID_SIZE // 2),
                    (center_x + GRID_SIZE // 4, center_y + GRID_SIZE // 2)
                ])
            else:
                pygame.draw.circle(screen, YELLOW, (center_x, center_y), GRID_SIZE // 2)
        else:
            # Draw Pac-Man with mouth closed
            pygame.draw.circle(screen, YELLOW, (center_x, center_y), GRID_SIZE // 2)

class Ghost:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.direction = random.choice([UP, DOWN, LEFT, RIGHT])
        self.speed = 1
        self.move_timer = 0

    def update(self, pacman):
        self.move_timer += 1
        if self.move_timer >= self.speed:
            self.move_timer = 0
            
            # Simple AI: try to move toward Pac-Man when not powered up, away when powered up
            if pacman.power_up > 0:
                # Run away from Pac-Man
                if self.x < pacman.x and self.can_move(LEFT):
                    self.direction = LEFT
                elif self.x > pacman.x and self.can_move(RIGHT):
                    self.direction = RIGHT
                elif self.y < pacman.y and self.can_move(UP):
                    self.direction = UP
                elif self.y > pacman.y and self.can_move(DOWN):
                    self.direction = DOWN
            else:
                # Chase Pac-Man
                if self.x < pacman.x and self.can_move(RIGHT):
                    self.direction = RIGHT
                elif self.x > pacman.x and self.can_move(LEFT):
                    self.direction = LEFT
                elif self.y < pacman.y and self.can_move(DOWN):
                    self.direction = DOWN
                elif self.y > pacman.y and self.can_move(UP):
                    self.direction = UP
            
            # If current direction is blocked, choose a random new direction
            if not self.can_move(self.direction):
                possible_directions = []
                for direction in [UP, DOWN, LEFT, RIGHT]:
                    if self.can_move(direction):
                        possible_directions.append(direction)
                
                if possible_directions:
                    self.direction = random.choice(possible_directions)
                else:
                    self.direction = STOP
            
            # Move the ghost
            if self.can_move(self.direction):
                self.x += self.direction[0]
                self.y += self.direction[1]

    def can_move(self, direction):
        new_x = self.x + direction[0]
        new_y = self.y + direction[1]
        
        # Check boundaries
        if new_x < 0 or new_x >= GRID_WIDTH or new_y < 0 or new_y >= GRID_HEIGHT:
            return False
            
        # Check if the new position is a wall
        if maze[new_y][new_x] == 1:
            return False
            
        return True

    def draw(self):
        center_x = self.x * GRID_SIZE + GRID_SIZE // 2
        center_y = self.y * GRID_SIZE + GRID_SIZE // 2
        
        # Draw ghost body
        if pacman.power_up > 0:
            # Flash blue and white when Pac-Man has power-up
            if (pacman.power_up // 10) % 2 == 0:
                color = BLUE
            else:
                color = WHITE
        else:
            color = self.color
            
        pygame.draw.circle(screen, color, (center_x, center_y), GRID_SIZE // 2)
        pygame.draw.rect(screen, color, (center_x - GRID_SIZE // 2, center_y, GRID_SIZE, GRID_SIZE // 2))
        
        # Draw ghost eyes
        pygame.draw.circle(screen, WHITE, (center_x - GRID_SIZE // 4, center_y - GRID_SIZE // 8), GRID_SIZE // 6)
        pygame.draw.circle(screen, WHITE, (center_x + GRID_SIZE // 4, center_y - GRID_SIZE // 8), GRID_SIZE // 6)
        
        # Draw ghost pupils
        pupil_offset_x = 0
        pupil_offset_y = 0
        
        if self.direction == LEFT:
            pupil_offset_x = -2
        elif self.direction == RIGHT:
            pupil_offset_x = 2
        elif self.direction == UP:
            pupil_offset_y = -2
        elif self.direction == DOWN:
            pupil_offset_y = 2
            
        pygame.draw.circle(screen, BLACK, (center_x - GRID_SIZE // 4 + pupil_offset_x, center_y - GRID_SIZE // 8 + pupil_offset_y), GRID_SIZE // 10)
        pygame.draw.circle(screen, BLACK, (center_x + GRID_SIZE // 4 + pupil_offset_x, center_y - GRID_SIZE // 8 + pupil_offset_y), GRID_SIZE // 10)

def draw_maze():
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            
            if maze[y][x] == 1:  # Wall
                pygame.draw.rect(screen, BLUE, rect)
            elif maze[y][x] == 2:  # Dot
                pygame.draw.circle(screen, WHITE, (x * GRID_SIZE + GRID_SIZE // 2, y * GRID_SIZE + GRID_SIZE // 2), 2)
            elif maze[y][x] == 3:  # Power pellet
                pygame.draw.circle(screen, WHITE, (x * GRID_SIZE + GRID_SIZE // 2, y * GRID_SIZE + GRID_SIZE // 2), 6)

def draw_score():
    font = pygame.font.SysFont('Arial', 24)
    score_text = font.render(f'Score: {pacman.score}', True, WHITE)
    lives_text = font.render(f'Lives: {pacman.lives}', True, WHITE)
    screen.blit(score_text, (10, HEIGHT - 30))
    screen.blit(lives_text, (WIDTH - 100, HEIGHT - 30))

def check_collision():
    for ghost in ghosts:
        if pacman.x == ghost.x and pacman.y == ghost.y:
            if pacman.power_up > 0:
                # Pac-Man eats the ghost
                ghost.x = 9
                ghost.y = 9
                pacman.score += 200
            else:
                # Ghost catches Pac-Man
                pacman.lives -= 1
                pacman.x = 10
                pacman.y = 16
                pacman.direction = STOP
                pacman.next_direction = STOP
                
                # Reset ghosts
                for g in ghosts:
                    g.x = random.randint(8, 11)
                    g.y = random.randint(8, 11)
                
                if pacman.lives <= 0:
                    return False
    return True

def check_win():
    # Check if all dots and power pellets are collected
    for row in maze:
        if 2 in row or 3 in row:
            return False
    return True

# Create game objects
pacman = PacMan()
ghosts = [
    Ghost(9, 9, RED),
    Ghost(10, 9, PINK),
    Ghost(11, 9, CYAN),
    Ghost(10, 10, ORANGE)
]

# Game loop
running = True
game_over = False
win = False

while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                pacman.next_direction = UP
            elif event.key == pygame.K_DOWN:
                pacman.next_direction = DOWN
            elif event.key == pygame.K_LEFT:
                pacman.next_direction = LEFT
            elif event.key == pygame.K_RIGHT:
                pacman.next_direction = RIGHT
            elif event.key == pygame.K_r and (game_over or win):
                # Reset game
                pacman = PacMan()
                ghosts = [
                    Ghost(9, 9, RED),
                    Ghost(10, 9, PINK),
                    Ghost(11, 9, CYAN),
                    Ghost(10, 10, ORANGE)
                ]
                # Reset maze
                for y in range(GRID_HEIGHT):
                    for x in range(GRID_WIDTH):
                        if maze[y][x] == 0 and random.random() < 0.1:
                            maze[y][x] = 2
                game_over = False
                win = False
    
    if not game_over and not win:
        # Update game objects
        pacman.update()
        for ghost in ghosts:
            ghost.update(pacman)
        
        # Check for collisions
        if not check_collision():
            game_over = True
        
        # Check for win
        if check_win():
            win = True
    
    # Draw everything
    screen.fill(BLACK)
    draw_maze()
    pacman.draw()
    for ghost in ghosts:
        ghost.draw()
    draw_score()
    
    # Display game over or win message
    if game_over:
        font = pygame.font.SysFont('Arial', 48)
        text = font.render('GAME OVER', True, RED)
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - text.get_height() // 2))
        
        font = pygame.font.SysFont('Arial', 24)
        text = font.render('Press R to restart', True, WHITE)
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 + 50))
    
    if win:
        font = pygame.font.SysFont('Arial', 48)
        text = font.render('YOU WIN!', True, YELLOW)
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - text.get_height() // 2))
        
        font = pygame.font.SysFont('Arial', 24)
        text = font.render('Press R to restart', True, WHITE)
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 + 50))
    
    # Update the display
    pygame.display.flip()
    
    # Cap the frame rate
    clock.tick(FPS)

pygame.quit()
sys.exit()