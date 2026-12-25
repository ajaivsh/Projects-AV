import random
import sys
import pygame

#initialize pygame
pygame.init()

# Screen dimensions & grid settings
CELL_SIZE = 30
COLS, ROWS = 20, 14              
WIDTH, HEIGHT = (COLS * CELL_SIZE, ROWS * CELL_SIZE)
FPS = 8  # Controls game speed

# Colors (R, G, B)
WHITE = (255, 255, 255)
GREEN = (46, 204, 113)
DARK_GREEN = (39, 174, 96)
RED = (231, 76, 60)
GREY = (40, 40, 40)
DEEP_BLACK=(1,1,1)

# Setup display and clock
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 22, bold=True)

def get_random_food(snake):
    """Spawn food on a grid cell not occupied by the snake."""
    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)
        if (x, y) not in snake:
            return (x, y)

def draw_grid():
    """Draw subtle background grid lines."""
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GREY, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GREY, (0, y), (WIDTH, y))

def main_game():
    """Runs the game by drawing each frame"""
    # Initial snake position (3 segments) and movement direction
    start_x = (COLS // 4) * CELL_SIZE
    start_y = (ROWS // 2) * CELL_SIZE
    snake = [(start_x - i * CELL_SIZE, start_y) for i in range(3)]
    direction = (CELL_SIZE, 0)  # Moving right
    food = get_random_food(snake)
    score=0

    running = True
    while running:
        # 1. Handle Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_UP, pygame.K_w) and direction != (
                    0,
                    CELL_SIZE,
                ):
                    direction = (0, -CELL_SIZE)
                elif event.key in (
                    pygame.K_DOWN,
                    pygame.K_s,
                ) and direction != (0, -CELL_SIZE):
                    direction = (0, CELL_SIZE)
                elif event.key in (
                    pygame.K_LEFT,
                    pygame.K_a,
                ) and direction != (CELL_SIZE, 0):
                    direction = (-CELL_SIZE, 0)
                elif event.key in (
                    pygame.K_RIGHT,
                    pygame.K_d,
                ) and direction != (-CELL_SIZE, 0):
                    direction = (CELL_SIZE, 0)
                elif event.key == pygame.K_ESCAPE:
                    choice = pause_screen()
                    if choice == "menu":
                        return score,"menu"

        # 2. Update Snake Position
        head_x, head_y = snake[0]
        new_head = ((head_x + direction[0]) % WIDTH,(head_y + direction[1]) % HEIGHT,)
        
        # Check self collision
        if ( new_head in snake):
            running = False
            continue

        snake.insert(0, new_head)

        # Check if food is eaten
        if new_head == food:
            score += 10
            food = get_random_food(snake)
        else:
            snake.pop()  # Remove tail if no food eaten

        # 3. Render Everything
        screen.fill(DEEP_BLACK)

        draw_grid()

        # Draw food
        pygame.draw.rect(
            screen, RED, (food[0], food[1], CELL_SIZE, CELL_SIZE)
        )

        # Draw snake (lighter green for head, darker for body)
        for i, segment in enumerate(snake):
            color = GREEN if i == 0 else DARK_GREEN
            pygame.draw.rect(
                screen,
                color,
                (segment[0], segment[1], CELL_SIZE, CELL_SIZE),
            )

        # Draw score
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()
        clock.tick(FPS)

    return score,"game_over"
    
def pause_screen():
    """Freeze the game until Esc is pressed again."""
    # Dim the frozen frame so it's clear the game is paused
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 150))          # black, ~60% opaque
    screen.blit(overlay, (0, 0))

    msg1 = font.render("PAUSED", True, RED)
    msg2 = font.render("Press esc to Resume", True, WHITE)
    msg3 = font.render("Press M to return to Main Menu", True, WHITE)
    screen.blit(msg1, msg1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 10)))
    screen.blit(msg2, msg2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 25)))
    screen.blit(msg3, msg3.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50)))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return ""
            if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
                return "menu"                   
        clock.tick(60)

def main_menu():
    """Display the Main Menu and wait for Play or Quit"""
    screen.fill(DEEP_BLACK)
    msg1 = font.render(f"SNAKE", True, RED)
    msg2 = font.render("Press S to Start", True, WHITE)
    msg3 = font.render("Press Q to Quit",True,WHITE)

    screen.blit(msg1, msg1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
    screen.blit(msg2, msg2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))
    screen.blit(msg3, msg3.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 60)))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s:
                    return "play"
                if event.key == pygame.K_q:
                    return "quit"
        clock.tick(60)

def game_over_screen(score):
    """Display Game Over message and wait for Restart or Quit."""
    screen.fill(DEEP_BLACK)
    msg1 = font.render(f"Game Over! Final Score: {score}", True, RED)
    msg2 = font.render("Press R to Restart", True, WHITE)
    msg4 = font.render("Press M to return to Main Menu", True, WHITE)

    screen.blit(msg1, msg1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
    screen.blit(msg2, msg2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))
    screen.blit(msg4, msg4.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 60)))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return "play"
                if event.key == pygame.K_m:
                    return "menu"
        clock.tick(60)

def main():
    """Game state loop"""
    state = "menu"
    score=0

    while state != "quit":
        if state == "menu":
            state = main_menu()
        elif state == "play":
            score,state = main_game()
        elif state == "game_over":
            state = game_over_screen(score)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
