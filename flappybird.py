import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird – Advanced Edition")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 120, 255)
YELLOW = (255, 215, 0)
GREEN = (0, 200, 0)
RED = (255, 50, 50)
BLACK = (0, 0, 0)

# Load backgrounds for levels
def load_bg(filename):
    try:
        bg = pygame.image.load(filename)
        return pygame.transform.scale(bg, (WIDTH, HEIGHT))
    except:
        return None

background1 = load_bg("background.png")  # for Level 1
background2 = load_bg("background2.png")  # for Level 2
background3 = load_bg("background3.png")  # for Level 3

# Fonts
title_font = pygame.font.SysFont("comicsansms", 48, bold=True)
desc_font = pygame.font.SysFont("arial", 22)
button_font = pygame.font.SysFont("arial", 28, bold=True)
font = pygame.font.SysFont("arial", 30)

# Bird setup
bird_x = 80
bird_radius = 15

# Function to draw pipes
def draw_pipes(pipes):
    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, pipe["top"])
        pygame.draw.rect(screen, GREEN, pipe["bottom"])

# Function to create a new pipe
def create_pipe(gap_size):
    gap_y = random.randint(150, HEIGHT - 150)
    pipe_width = 70
    pipe_x = WIDTH
    return {
        "top": pygame.Rect(pipe_x, 0, pipe_width, gap_y - gap_size // 2),
        "bottom": pygame.Rect(pipe_x, gap_y + gap_size // 2, pipe_width, HEIGHT - (gap_y + gap_size // 2))
    }

# Function: Start screen
def show_start_screen():
    try:
        bird_img = pygame.image.load("bird.png")
        bird_img = pygame.transform.scale(bird_img, (100, 100))
    except:
        bird_img = None

    while True:
        if background1:
            screen.blit(background1, (0, 0))
        else:
            screen.fill((0, 0, 0))

        title = title_font.render("Flappy Bird", True, YELLOW)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 80))

        if bird_img:
            screen.blit(bird_img, (WIDTH // 2 - bird_img.get_width() // 2, 160))

        # Description text lines with alternating red/green color
        description_lines = [
            "Welcome to Flappy Bird – Advanced Edition!",
            "Fly through pipes and score points!",
            "Levels increase speed and challenge.",
            "Press SPACE to flap your wings."
        ]
        y_offset = 280
        for i, line in enumerate(description_lines):
            color = RED if i % 2 == 0 else GREEN
            desc_text = desc_font.render(line, True, color)
            screen.blit(desc_text, (WIDTH // 2 - desc_text.get_width() // 2, y_offset))
            y_offset += 35

        button_rect = pygame.Rect(WIDTH // 2 - 80, 450, 160, 50)
        pygame.draw.rect(screen, BLUE, button_rect, border_radius=12)
        button_text = button_font.render("START GAME", True, WHITE)
        screen.blit(button_text, (WIDTH // 2 - button_text.get_width() // 2, 460))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and button_rect.collidepoint(event.pos):
                return

# Function: Main game
def main_game():
    global bird_x

    level = 1
    gravity = 0.5
    flap_power = -8
    pipe_speed = 3
    gap_size = 180
    score = 0
    bird_y = HEIGHT // 2
    bird_vel = 0

    pipes = [create_pipe(gap_size)]
    clock = pygame.time.Clock()
    running = True

    while running:
        # Select background based on level
        if level == 1 and background1:
            screen.blit(background1, (0, 0))
        elif level == 2 and background2:
            screen.blit(background2, (0, 0))
        elif level == 3 and background3:
            screen.blit(background3, (0, 0))
        else:
            screen.fill(BLUE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird_vel = flap_power

        # Bird physics
        bird_vel += gravity
        bird_y += bird_vel

        # Pipe movement
        for pipe in pipes:
            pipe["top"].x -= pipe_speed
            pipe["bottom"].x -= pipe_speed

        # Add new pipes
        if pipes[-1]["top"].x < WIDTH - 200:
            pipes.append(create_pipe(gap_size))

        # Remove off-screen pipes and update score
        if pipes[0]["top"].x < -70:
            pipes.pop(0)
            score += 1

        # Level progression
        if score == 5:
            level = 2
            pipe_speed = 4
            gap_size = 160
        elif score == 10:
            level = 3
            pipe_speed = 5
            gap_size = 140

        # Draw bird
        pygame.draw.circle(screen, YELLOW, (bird_x, int(bird_y)), bird_radius)

        # Draw pipes
        draw_pipes(pipes)

        # Collision detection
        for pipe in pipes:
            if pipe["top"].collidepoint(bird_x, bird_y) or pipe["bottom"].collidepoint(bird_x, bird_y):
                running = False

        if bird_y > HEIGHT or bird_y < 0:
            running = False

        # Draw score and level
        score_text = font.render(f"Score: {score}", True, WHITE)
        level_text = font.render(f"Level: {level}", True, WHITE)
        screen.blit(score_text, (10, 10))
        screen.blit(level_text, (10, 40))

        pygame.display.update()
        clock.tick(60)

    show_game_over(score)

# Function: Game Over Screen
def show_game_over(score):
    while True:
        screen.fill(BLACK)
        over_text = title_font.render("GAME OVER", True, RED)
        score_text = font.render(f"Your Score: {score}", True, WHITE)
        restart_text = button_font.render("CLICK TO RESTART", True, BLUE)

        screen.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, 180))
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 280))
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, 380))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                main_game()
                return

# Run Game
if __name__ == "__main__":
    show_start_screen()
    main_game()
    pygame.quit()
    sys.exit()
